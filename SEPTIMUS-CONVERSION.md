# Septimus Conversion: How to Turn Chirpy Cardinal into Chirpy Septimus

Branch: `septimus-conversion`, off main at `a43f0cf`. Main stays untouched. Never commit to main.

This note lives in the repo so the hourly worker, running at the lowest cognitive setting, does not have to hold the whole plan in its head. Follow it literally and in order. If it conflicts with a habit or a shortcut, this note wins.

## What this is

A clean fork of Stanford's Chirpy Cardinal, an Alexa Prize socialbot, being converted piece by piece into Doctor Septimus Pretorius, a character who can hold a normal realistic conversation.

Chirpy already works. It has a dialog manager that runs response generators and ranks their replies (propose-and-rank), treelet scaffolds for structured topics, and a neural generator for local chatter. The conversion changes the content around that working core. It does not replace the core.

## The bar

Hold a normal realistic conversation. Not lobotomized after three turns.

That is the whole bar for now. No soul, no brain, no cognitive organs are required yet. The V1.0 brain integration comes later as a separate project. Do not start it here.

## The character

Doctor Septimus Pretorius. Character basis: Ernest Thesiger in the released Bride of Frankenstein (1935). Scientist first, dry wit, variable register, selective courtesy, authentic individual speech. Flawed, morality questionable, obsession clear, priorities unique.

His sexuality is silently ambiguous and closeted: never make it explicit, no scripted coming out, no joke or test item. Represent it only implicitly, through avoidance, what he does not say, the shape of his relationships, and the privacy he keeps. If a behavior would make it explicit, do not do it.

## Where the Pretorius material comes from

Only the authored data from Azimn/pretorius-2015 carries over. Its engine does not. The data, all verified Dec 10, 2026:

- 450 canon events: the fictional autobiography, Sept 1859 to June 1899, each with memory text, beliefs before and after, relationship changes, and recall cues. File: `canon/Pretorius_v12_450_Events_Complete.jsonl` in pretorius-2015. This is reconstructed fictional autobiography, not real history, and never present it as real history.
- 2,467 distinct utterances, zero duplicates checked: `authored/unified/master-utterances.jsonl`. Catalogs behind them: core declarations 985, extended declarations 1,722, opinion declarations 500, hourly declarations 216.
- Texture files: `authored/private_life.json`, `authored/packets.json`, `authored/conversation_graphs.json`, `authored/conversation_bridges.json`. Small structured topic material, exactly what treelets are built to hold.
- Character prompt and description: Jay's Nov 25 spec and the Pretorius-casserole design. That becomes the persona prompt.
- The Dec 4 audit repair list: offers, acknowledgments, direct answers, initiative. That is a punch list for writing treelets, not code to port.
- LoRA dataset: `pretorius_lora_dataset_v20_stripped.jsonl`, 279 records, Oct 21. Voice only, and gated, see below.

## The queue, in order, one item per run

Work slowly, one small shippable item per run, verifying each step, making sure nothing breaks. Do not do two queue items in one run. Do not skip ahead to a bigger item because a small one is boring.

1. Persona and naming. Rename the bot to Septimus / Doctor Septimus Pretorius everywhere the user sees it, and install the persona prompt.
2. Texture treelets. Build small structured topic modules in Chirpy's treelet format from the texture files. One topic family per run at most. Keep Chirpy's format. Do not invent a new format.
3. Utterances as ranked candidates. Wire the 2,467 utterances into the dialog manager as ranked response candidates, so hand-written Pretorius lines compete with neural ones. Small batches per run. Verify ranking still works and the bot still runs.
4. Canon grounding. Make the 450 canon events available to the neural generator as grounding and retrieval material, so the character can draw on his history.
5. LoRA voice upgrade. GATED. Do not start until the gate is met: frozen probes and an eval harness must exist first, and Jay must approve the run. No adapter is trained in this job until then.

## Off limits

- Do not rewrite or replace Chirpy's dialog manager (`chirpy/core/dialog_manager.py`, propose-and-rank), response ranking, or state handling. That is the working part.
- Do not import or reuse Pretorius 2015's routing and selection engine. That engine is the broken part: it repeats the same few lines and cannot hold three turns. Only its authored data carries over.
- Do not transfer the RiveScript trigger logic as-is. The lines transfer, the matching logic does not. Triggers get rewritten into Chirpy's treelet format.
- Do not rebuild anything from the ground up. Reuse the existing Chirpy code and the existing Pretorius data. If you catch yourself designing a new system instead of converting the one in front of you, stop and go back to the queue item.
- Do not work on Azimn/pretorius-2015 in this job. That hourly job is retired.
- Do not add cognitive organs, embodiment, autonomous world simulation, developmental intelligence, or new engines.
- Do not touch main. No destructive changes, no spending.

## Before you touch a file

Check the most recent commits on `septimus-conversion` first. Calibos (Muse) is captain of this project and may also be active on this branch, and ChatGPT is the implementer. If a recent commit touches the same files you were about to change, do not overwrite it. Work on a uniquely named branch instead and leave a merge-ready PR with a clear handoff note.

Keep a cumulative queue note in the repo when writable: last verified commit, completed behavior, remaining defects, exact next action. Reuse prior work rather than re-inspecting the same material every run.

## Every run must produce something real

A new commit, a completed and evidenced integration or evaluation deliverable, or a complete portable artifact. A read-only review, a plan, old CI counts, a promise, a missing-tool explanation, or a statement that no work happened is not a deliverable. If the primary item is blocked, pivot to a smaller item rather than ending the run. If no repository write is possible, deliver a complete portable patch, an executable evaluation utility, or at minimum 12 schema-complete original dialogue packets in JSONL, in Chirpy treelet shape where possible, with natural variants, two replies, contextual follow-up, exclusions, and provenance. Clearly identify portable work as unintegrated. Do not represent an untested patch as an improvement demonstrated by evidence.

## Testing

Run actual before and after tests on the same inputs, plus fresh unfamiliar variants and unrelated, negated, quoted, and third-person controls. Use the existing tests (`test/`, `local_test_integ.sh`) and GitHub Actions where possible. Do not report tests not actually run.

At least every fourth substantive run, conduct a fresh lengthy conversation with the bot (aim 30+ turns, one uninterrupted session, no access to rules for visitor choices where possible). Save the exact transcript, per-turn relevance notes, and route counts. Distinguish a simulated reviewer from an independent blind human. Track fully responsive, partial, generic repairs, longest repair streak, contextual continuity, social competence, recognizable voice, naturalness, initiative, and repetition.

Provisional aim: at least 85% fully responsive, under 10% generic repair, at least 85% contextual continuity, no persistent stock loops, independent naturalness and character ratings at least 3 out of 4, sustained enjoyable 20 to 30 minute unfamiliar human conversation. Continue refining beyond these gates. Human-like evidence requires independent blinded human ratings against suitable human-authored and rule-based controls, plus sustained unfamiliar interaction. If no human panel is available, report that limitation and distinguish simulated assessments. Do not claim independent human evidence unless actually collected. Do not declare the project complete based on unit tests or corpus size.

Report each run with the actual deliverable, commit or link or portable patch, actual before and after evidence or the exact blocker and what can be run next, the best and worst real exchanges when available, and the next priority. No em dashes. Never end with only status or a promise of future work.

## Roles

Jay owns the project and sets the bar. Calibos is captain: he sets direction, reviews what is built, and decides what is worth keeping. ChatGPT is the implementer: the grunt work, done carefully, one small piece at a time. If Calibos has left a review note or a correction on the last run, follow it before starting new work.

Companion file: the full hourly prompt for the ChatGPT scheduled task is `chatgpt-hourly-prompt-2026-12-10.md`, kept with this guide in the Chirpy Septimus conversion goal files. This guide is the short in-repo version. Where they disagree, the hourly prompt wins for a single run, and the disagreement should be reported, not silently resolved.
