"""Run the original support services locally. This cannot qualify a baseline."""
import argparse
import contextlib
import json
import os
from pathlib import Path
import signal
import socket
import subprocess
import sys
import time
import urllib.request

from prepare import IMAGES, UPSTREAM, TRANSFER, git
from runtime import PROBES, configure, valid
from run import session

ENVIRONMENTS = {'question': 'cls37', 'dialogact': 'cls37', 'gpt2ed': 'model37',
                'corenlp': 'stan37', 'stanfordnlp': 'stan37', 'g2p': 'test37'}
BOOT = """import os,sys
extra = os.environ.pop('CLASSIFIER_PACKAGES')
if extra:
    sys.path.insert(next(i for i,p in enumerate(sys.path) if p.endswith('site-packages')), extra)
from gunicorn.app.wsgiapp import run
run()
"""


@contextlib.contextmanager
def service(name, work, venvs, port):
    app = work / IMAGES[name].split('@')[0].split('/')[-1] / 'app'
    for file in ('app.py', 'remote_module.py'):
        if (app / file).read_bytes() != git('show', UPSTREAM + ':docker/' + app.parent.name + '/app/' + file):
            raise ValueError('local service source mismatch')
    packages = str(work / (name + '-deps')) if name in ('question', 'dialogact') else ''
    child = dict(os.environ, HOME=str(work / 'home'), PYTHONPATH='', PYTHONNOUSERSITE='1',
                 NLTK_DATA=str(work / 'nltk'), CLASSIFIER_PACKAGES=packages,
                 CORENLP_HOME=str(work / 'stanford-corenlp-full-2018-10-05'),
                 AWS_EC2_METADATA_DISABLED='true', WANDB_DISABLED='true', WANDB_MODE='disabled',
                 OMP_NUM_THREADS='2', MKL_NUM_THREADS='2', OPENBLAS_NUM_THREADS='1',
                 NO_PROXY='*', no_proxy='*')
    if name == 'corenlp':
        child['_JAVA_OPTIONS'] = '-Xmx4g -XX:+UseSerialGC -XX:ActiveProcessorCount=3'
    python = venvs / ENVIRONMENTS[name] / 'bin/python'
    url = 'http://127.0.0.1:' + str(port)
    with (work / (name + '.log')).open('w') as log:
        proc = subprocess.Popen([str(python), '-c', BOOT, '--workers', '1', '--timeout',
                                 '360', '--bind', '127.0.0.1:' + str(port), 'app:app'],
                                cwd=str(app), env=child, start_new_session=True,
                                stdout=log, stderr=subprocess.STDOUT)
        try:
            yield proc, url
        finally:
            try:
                os.killpg(proc.pid, signal.SIGTERM)
                proc.wait(timeout=12)
            except subprocess.TimeoutExpired:
                os.killpg(proc.pid, signal.SIGKILL)
                proc.wait()
            except ProcessLookupError:
                proc.wait()


def check(name, proc, url):
    deadline = time.monotonic() + 180
    while time.monotonic() < deadline:
        if proc.poll() is not None:
            raise RuntimeError(name + ' stopped, see service log')
        try:
            request = urllib.request.Request(url, json.dumps(PROBES[name]).encode(),
                                             {'Content-Type': 'application/json'})
            with urllib.request.urlopen(request, timeout=120) as response:
                data = json.load(response)
            if not valid(name, data):
                raise ValueError(name + ' returned unusable output')
            if name == 'corenlp':
                sample = [t['word'] for t in data['sentences'][0]['tokens']]
            elif name == 'stanfordnlp':
                sample = [w['_text'] for w in json.loads(data['response'])['_sentences'][0]['_words']]
            elif name == 'gpt2ed':
                sample = data['responses']
            else:
                sample = data['response']
            print(name, 'ready', flush=True)
            return {'ok': True, 'request': PROBES[name], 'sample': sample}
        except urllib.error.HTTPError:
            raise
        except (urllib.error.URLError, ConnectionError):
            time.sleep(1)
    raise TimeoutError(name)


def diagnose(work, venvs, report):
    env = dict(os.environ)
    if env.get('SEPTIMUS_PERSONA_EXPERIMENT') == '1':
        raise ValueError('disable experimental conditioning')
    configure(env, smoke=True)
    # Keep BlenderBot and Elasticsearch disconnected for the support-only diagnostic.
    services = report['services']
    ports = {n: 3100 + 100*i for i, n in enumerate(PROBES) if n in IMAGES}
    for port in list(ports.values()) + [9000]:
        with socket.socket() as sock:
            sock.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
            sock.bind(('127.0.0.1', port))
    transfer = work / 'gpt2ed/app/transfer-learning-conv-ai'
    head = subprocess.check_output(['git', 'rev-parse', 'HEAD'], cwd=str(transfer)).decode().strip()
    if head != TRANSFER or subprocess.call(['git', 'diff', '--quiet', 'HEAD'], cwd=str(transfer)):
        raise ValueError('transfer-learning-conv-ai checkout mismatch')
    # The pinned agent never registers GPT2ED. Test it separately to limit peak RAM.
    with service('gpt2ed', work, venvs, ports['gpt2ed']) as handle:
        services['gpt2ed'] = check('gpt2ed', *handle)
    with contextlib.ExitStack() as stack:
        pending = {}
        for name in ('corenlp', 'stanfordnlp', 'question', 'dialogact', 'g2p'):
            proc, url = stack.enter_context(service(name, work, venvs, ports[name]))
            pending[name] = proc, url
            services[name] = check(name, proc, url)
            env[name + '_URL'] = url
        env['dialog_act_URL'] = env['dialogact_URL']
        report['cardinal'] = session(UPSTREAM, env, True)
        if any(proc.poll() is not None for proc, _ in pending.values()):
            raise RuntimeError('support service stopped during session')
        if report['cardinal']['status'] == 'diagnostic_only':
            report['status'] = 'support_diagnostic_only'


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('work', type=Path)
    parser.add_argument('venvs', type=Path)
    parser.add_argument('--out', type=Path, required=True)
    args = parser.parse_args()
    report = dict(status='blocked', services={}, images=IMAGES, transfer=TRANSFER,
                  blenderbot=False, entitylinker=False, elasticsearch=False, quality_parity_verified=False,
                  gpt2ed='independent probe only')
    with args.out.open('x', encoding='utf8') as output:
        try:
            diagnose(args.work.resolve(), args.venvs.resolve(), report)
        except Exception as exc:
            report['error'] = type(exc).__name__
            raise
        finally:
            json.dump(report, output, indent=2)
            output.write('\n')
    print(report['status'])
    sys.exit(2 if report['status'] == 'blocked' else 0)
