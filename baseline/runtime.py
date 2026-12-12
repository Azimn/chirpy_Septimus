"""Provision seven services and verify the separate neural entity linker."""
import hashlib
import json
import math
from pathlib import Path
import shutil
import subprocess
import tempfile
import time
import urllib.request

HERE = Path(__file__).resolve().parent
UPSTREAM = 'a43f0cf3cc21c406a4acd60428d53c44c15f5947'
RECOVERY = 'ec9ec52a54744a299877b90b6b1e1f59b88c1af2'
PARLAI = '3e1d1c646733ea6fd6a1d00984ec7b8ba58a0b73'
MODEL = 'blender_distilled.pth.checkpoint'
INDICES = ('enwiki-20201201-articles', 'enwiki-20201201-sections', 'phone_doc-0520-3')
IMAGES = json.loads((HERE / 'images.json').read_text())
TEXT = 'I like drawing trees.'
PROBES = {
    'question': {'utterance': 'Do you like trees?'},
    'dialogact': {'instances': [{'context': '', 'utterance': TEXT}]},
    'corenlp': {'text': TEXT, 'annotators': 'pos,ner,parse,sentiment'},
    'stanfordnlp': {'text': TEXT},
    'gpt2ed': {'history': [TEXT]},
    'g2p': {'text': 'garden'},
    'blenderbot': {'history': [TEXT, 'Where do you draw?', 'In my garden.'],
                   'config': {'temperature': 0.7, 'top_k': 5, 'top_p': 0.9, 'min_length': 10}},
    'entitylinker': {'context': ['i visited paris last year'], 'spans': [['paris']]},
}
MANAGED = tuple(n for n in PROBES if n != 'entitylinker')


def git(*args):
    return subprocess.check_output(['git', *args], cwd=str(HERE.parent))


def configure(env, smoke=False):
    env.update(AWS_EC2_METADATA_DISABLED='true', PYTHONHASHSEED='101')
    if smoke:
        env.update(ES_HOST='127.0.0.1', ES_PORT='1', ES_SCHEME='http', ES_USER='',
                   ES_PASSWORD='', NO_PROXY='*', no_proxy='*')
    for key in ('ES_USER', 'ES_PASSWORD'):
        env.setdefault(key, '')
    for port, name in enumerate(PROBES, 31):
        key = name + '_URL'
        if smoke:
            env[key] = 'http://127.0.0.1:1'
        else:
            if name == 'dialogact' and not env.get(key):
                env[key] = env.get('dialog_act_URL', '')
            local_port = 4086 if name == 'entitylinker' else port * 100
            env[key] = env.get(key) or 'http://127.0.0.1:' + str(local_port)
    env['dialog_act_URL'] = env['dialogact_URL']


def finite(x):
    return type(x) in (int, float) and math.isfinite(x)


def strings(values):
    return isinstance(values, list) and bool(values) and all(
        isinstance(x, str) and x.strip() for x in values)


def valid(name, data):
    if not isinstance(data, dict) or data.get('error'):
        return False
    response = data.get('response')
    try:
        if name == 'entitylinker':
            rows = data['result']
            return (isinstance(rows, list) and bool(rows)
                    and all(isinstance(r, list) and len(r) == 3 and strings([r[0], r[2]])
                            and finite(r[1]) for r in rows)
                    and any(r[2].lower() == 'paris' for r in rows))
        if name == 'question':
            return finite(response[0]) and 0 <= response[0] <= 1
        if name == 'dialogact':
            return all(finite(response[0][label]) and 0 <= response[0][label] <= 1
                       for label in ('closing', 'pos_answer', 'neg_answer'))
        if name == 'corenlp':
            return bool(data['sentences'][0]['tokens'])
        if name == 'stanfordnlp':
            return bool(json.loads(response)['_sentences'][0]['_words'])
        if name == 'g2p':
            return strings(response)
        if name == 'gpt2ed':
            return strings(data['responses'])
        if name == 'blenderbot':
            scores = data['response_probabilities']
            return (strings(data['responses']) and isinstance(scores, list)
                    and len(data['responses']) == len(scores) and all(map(finite, scores)))
    except (TypeError, KeyError, IndexError, ValueError):
        return False
    return False


def probe(name, url, timeout=30):
    request = urllib.request.Request(url, json.dumps(PROBES[name]).encode(),
                                     {'Content-Type': 'application/json'})
    with urllib.request.urlopen(request, timeout=timeout) as r:
        data = json.load(r)
    if not valid(name, data):
        raise ValueError('invalid service response')
    return len(data.get('responses', []))


def check_services(env, wait=0):
    results = {}
    deadline = time.monotonic() + wait
    pending = list(PROBES)
    while pending:
        for name in pending.copy():
            try:
                count = probe(name, env[name + '_URL'])
                results[name] = dict(ok=True, candidates=count)
                pending.remove(name)
            except Exception as exc:
                results[name] = dict(ok=False, error=type(exc).__name__)
        if not pending or time.monotonic() >= deadline:
            break
        time.sleep(2)
    return results


def fingerprint(folder):
    for name in (MODEL, MODEL + '.opt'):
        path = folder / name
        if not path.is_file() or not path.stat().st_size:
            raise ValueError('missing or empty ' + name)
    hashes = {}
    for path in sorted(folder.rglob('*')):
        if path.is_symlink():
            raise ValueError('use a self-contained checkpoint directory')
        if path.is_file():
            digest = hashlib.sha256()
            with path.open('rb') as f:
                for block in iter(lambda: f.read(1048576), b''):
                    digest.update(block)
            hashes[str(path.relative_to(folder))] = digest.hexdigest()
    return hashes


def build_model():
    with tempfile.TemporaryDirectory() as folder:
        for name in ('model.Dockerfile', 'model.txt'):
            shutil.copy(HERE / name, folder)
        for name in ('app.py', 'remote_module.py'):
            (Path(folder) / name).write_bytes(git('show', UPSTREAM + ':docker/blenderbot/app/' + name))
        subprocess.run(['docker', 'build', '--platform', 'linux/amd64', '-t',
                        'cardinal-local:3e1d1c6', '-f', str(Path(folder) / 'model.Dockerfile'),
                        folder], check=True)


def start_entity_linker(image, env, owned):
    """Only start a local image explicitly selected by the operator."""
    image_id = subprocess.check_output(
        ['docker', 'image', 'inspect', '--format', '{{.Id}}', image], text=True).strip()
    args = ['docker', 'run', '-d', '--rm', '-p', '127.0.0.1:4086:80', image_id]
    owned.append(subprocess.check_output(args, text=True).strip())
    env['entitylinker_URL'] = 'http://127.0.0.1:4086'
    return image_id


def start(folder, env, owned):
    build_model()
    for port, name in enumerate(MANAGED, 31):
        args = ['docker', 'run', '--platform', 'linux/amd64', '-d', '--rm',
                '-p', '127.0.0.1:{}:80'.format(port * 100)]
        if name == 'blenderbot':
            args += ['--mount', 'type=bind,source={},target=/deploy/app/blender_distilled,readonly'.format(folder),
                     'cardinal-local:3e1d1c6']
        else:
            args.append(IMAGES[name])
        owned.append(subprocess.check_output(args).decode().strip())
        env[name + '_URL'] = 'http://127.0.0.1:' + str(port * 100)
    env['dialog_act_URL'] = env['dialogact_URL']
