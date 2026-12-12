"""Isolated entity-linker screening. No Chirpy runtime imports or activation.
Run each provider in its own environment. A small closed KB is diagnostic only.
"""
import argparse
import json
import math
import os
import platform
import re
import subprocess
import tempfile
import time
from pathlib import Path

# Context is the previous bot turn; mention belongs to the current user turn.
CASES = [
    ("astronomy", "Which planet has the shortest orbit?", "mercury is closest", "mercury", "Mercury (planet)"),
    ("chemistry", "Which liquid metal is poisonous?", "mercury", "mercury", "Mercury (element)"),
    ("music", "Which Queen singer do you like?", "freddie mercury", "freddie mercury", "Freddie Mercury"),
    ("fruit", "What would you like in your pie?", "an apple", "apple", "Apple"),
    ("technology", "Who makes the iPhone?", "apple", "apple", "Apple Inc."),
    ("animal", "Which big cat lives in the Americas?", "jaguar", "jaguar", "Jaguar"),
    ("car", "What British luxury car brand?", "jaguar", "jaguar", "Jaguar Cars"),
    ("country", "Which country borders Israel?", "jordan", "jordan", "Jordan"),
    ("basketball", "Which basketball player wore number 23?", "michael jordan", "michael jordan", "Michael Jordan"),
    ("language", "Which programming language do you use?", "python", "python", "Python (programming language)"),
    ("snake", "Which large snake constricts prey?", "python", "python", "Python (genus)"),
    ("negative", "What are your plans?", "i might rest later", "later", None),
    ("quoted", "What does the word mean?", "i said the word later", "later", None),
    ("negated_entity", "Are we discussing astronomy?", "not mercury but venus", "venus", "Venus"),
    ("context_only", "We were discussing Mercury.", "i have no opinion", "opinion", None),
]
KB = [
    ("Mercury (planet)", "Closest planet to the Sun, short orbital period", ["Mercury"]),
    ("Mercury (element)", "Toxic liquid metal chemical element Hg", ["Mercury"]),
    ("Freddie Mercury", "Lead singer of the rock band Queen", ["Mercury", "Freddie Mercury"]),
    ("Apple", "Edible fruit often used in pies", ["apple"]),
    ("Apple Inc.", "Technology company making the iPhone", ["Apple"]),
    ("Jaguar", "Large spotted American wild cat", ["jaguar"]),
    ("Jaguar Cars", "British luxury automobile marque", ["jaguar"]),
    ("Jordan", "Country in the Middle East bordering Israel", ["Jordan"]),
    ("Michael Jordan", "American basketball player wearing number 23", ["Jordan", "Michael Jordan"]),
    ("Python (programming language)", "Computer programming language", ["Python"]),
    ("Python (genus)", "Genus of large constricting snakes", ["Python"]),
    ("Venus", "Second planet from the Sun", ["Venus"]),
]
def normalized(value):
    return re.sub(r"\s+", " ", value.replace("_", " ")).strip().casefold()
def span_at(context, utterance, mention):
    full = context + " " + utterance
    matches = list(re.finditer(r"(?<!\w)" + re.escape(mention) + r"(?!\w)", utterance, re.I))
    if len(matches) != 1:
        raise ValueError("ambiguous or absent target span")
    return full, len(context) + 1 + matches[0].start(), len(context) + 1 + matches[0].end()
def select(rows, full, start, end):
    # Rows are (start, end, title, confidence). Never link a context-only occurrence.
    exact = [r for r in rows if (r[0], r[1]) == (start, end)]
    if len(exact) > 1:
        raise ValueError("multiple predictions for exact span; inspect raw output")
    if not exact:
        return None, None
    _, _, title, score = exact[0]
    if score is not None and (not math.isfinite(score) or not 0 <= score <= 1):
        raise ValueError("invalid confidence")
    return title, score
def glinker():
    from glinker import ProcessorFactory
    model = os.environ.get("GLINKER_MODEL", "knowledgator/gliner-linker-base-v1.0")
    entities = [{"entity_id": str(i), "label": t, "description": d, "aliases": a}
                for i, (t,d,a) in enumerate(KB)]
    engine = ProcessorFactory.create_simple(model_name=model, device="cpu", threshold=0.5,
        template="{label}: {description}", entities=entities, external_entities=True)
    def predict(full, start, end):
        result = engine.execute({"texts": [full], "entities": [[
            {"text": full[start:end], "start": start, "end": end}]]})
        rows = []
        for item in result["l0_result"].entities:
            linked = item.linked_entity
            if linked is not None:
                score = getattr(linked, "confidence", getattr(linked, "score", None))
                rows.append((item.mention_start, item.mention_end, linked.label,
                             None if score is None else float(score)))
        return rows
    return predict
def relik():
    from relik import Relik
    model = os.environ.get("RELIK_MODEL", "sapienzanlp/relik-entity-linking-small")
    engine = Relik.from_pretrained(model, device="cpu")
    def predict(full, start, end):
        # End-to-end mention detection; no manufactured confidence.
        return [(s.start, s.end, s.label, None) for s in engine(full).spans]
    return predict
def lela():
    # Use upstream CLI and quickstart config. This tests full pipeline, not gold spans.
    root = Path(os.environ["LELA_ROOT"]).resolve()
    config = root / "config" / "quickstart.json"
    def predict(full, start, end):
        with tempfile.TemporaryDirectory() as d:
            inp, out = Path(d)/"input.txt", Path(d)/"output.jsonl"
            inp.write_text(full, encoding="utf-8")
            subprocess.run([os.sys.executable, "-m", "lela.cli", "--config", str(config),
                            "--input", str(inp), "--output", str(out)], cwd=root, check=True,
                           stdout=subprocess.DEVNULL, timeout=180)
            docs = [json.loads(line) for line in out.read_text().splitlines() if line.strip()]
            if len(docs) != 1:
                raise ValueError("unexpected LELA document count")
            rows = []
            for e in docs[0]["entities"]:
                if e.get("entity_id") and e.get("entity_title"):
                    rows.append((e["start"], e["end"], e["entity_title"], None))
            return rows
    return predict
def selftest():
    full, start, end = span_at("Mercury was mentioned.", "mercury is toxic", "mercury")
    assert full[start:end] == "mercury"
    assert select([(0,7,"Mercury (planet)",0.99)], full,start,end) == (None,None)
    assert select([(start,end,"Mercury (element)",0.7)], full,start,end) == ("Mercury (element)",0.7)
    for _, c,u,m,_ in CASES:
        f,a,b = span_at(c,u,m)
        assert f[a:b] == m
    print("Harness checks passed; no model inference performed.")
def main():
    p = argparse.ArgumentParser()
    p.add_argument("provider", choices=["glinker","relik","lela","selftest"])
    p.add_argument("--output", default="entity-linker-report.json")
    args = p.parse_args()
    if args.provider == "selftest":
        selftest()
        return
    report = {"provider":args.provider, "python":platform.python_version(),
              "platform":platform.platform(), "cases":[], "status":"incomplete"}
    try:
        t = time.perf_counter()
        predict = globals()[args.provider]()
        report["load_seconds"] = time.perf_counter()-t
        for name, context, utterance, mention, expected in CASES:
            full,start,end = span_at(context, utterance, mention)
            t = time.perf_counter()
            raw = predict(full,start,end)
            title,score = select(raw,full,start,end)
            report["cases"].append({"case":name,"context":context,"utterance":utterance,
                "mention":mention,"expected":expected,"predicted":title,"confidence":score,
                "exact_match": (title is None if expected is None else
                    title is not None and normalized(title)==normalized(expected)),
                "seconds":time.perf_counter()-t,"raw":raw})
        report["status"] = "screened"
    except Exception as e:
        report["error"] = repr(e)
        raise
    finally:
        report["completed"] = len(report["cases"])
        report["matches"] = sum(r["exact_match"] for r in report["cases"])
        Path(args.output).write_text(json.dumps(report,indent=2),encoding="utf-8")
if __name__ == "__main__":
    main()
