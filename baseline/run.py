"""Run upstream Cardinal before allowing a recovery comparison."""
import argparse
import io
import json
import os
from pathlib import Path
import shutil
import subprocess
import sys
import tempfile
import zipfile

from runtime import (HERE, UPSTREAM, RECOVERY, PARLAI, IMAGES, check_services,
                     configure, fingerprint, git, start, start_entity_linker)


def session(ref, env, smoke):
    with tempfile.TemporaryDirectory() as folder:
        snapshot = git('archive', '--format=zip', ref, 'agents', 'chirpy')
        with zipfile.ZipFile(io.BytesIO(snapshot)) as archive:
            archive.extractall(folder)
        out = Path(folder) / 'session.json'
        result = subprocess.run(
            [sys.executable, str(HERE / 'session.py'), 'smoke' if smoke else 'live', str(out)],
            cwd=folder, env=dict(env, CHIRPY_HOME=folder, COMMITID=ref, PYTHONPATH=''),
            stdout=subprocess.DEVNULL, timeout=240)
        if result.returncode or not out.exists():
            raise RuntimeError('agent process failed, check Python 3.7 and baseline/agent.txt')
        return dict(json.loads(out.read_text(encoding='utf8')), commit=ref)


def execute(args, report, owned):
    env = os.environ.copy()
    if env.get('SEPTIMUS_PERSONA_EXPERIMENT') == '1':
        raise ValueError('disable experimental conditioning')
    smoke = args.mode == 'smoke'
    configure(env, smoke)
    if args.mode == 'probe':
        report['services'] = check_services(env)
        report['status'] = ('endpoints_only' if all(x['ok'] for x in report['services'].values())
                            else 'blocked')
        return
    if not smoke:
        env['NO_PROXY'] = env['no_proxy'] = 'localhost,127.0.0.1'
        if not args.weights:
            raise ValueError('pass --weights with the original blender_distilled directory')
        folder = args.weights.resolve()
        report['files_sha256'] = fingerprint(folder)
        if not shutil.which('docker'):
            raise RuntimeError('Docker CLI unavailable')
        if args.mode == 'pair':
            git('cat-file', '-e', RECOVERY + '^{commit}')
        report['images'] = IMAGES
        report['parlai'] = PARLAI
        report['stage'] = 'service startup'
        if env.get('CARDINAL_ENTITYLINKER_IMAGE'):
            report['entitylinker_image_id'] = start_entity_linker(
                env['CARDINAL_ENTITYLINKER_IMAGE'], env, owned)
        start(folder, env, owned)
        report['stage'] = 'service readiness'
        report['services'] = check_services(env, wait=180)
        if not all(x['ok'] for x in report['services'].values()):
            return
    report['stage'] = 'cardinal'
    report['cardinal'] = session(UPSTREAM, env, smoke)
    report['status'] = report['cardinal']['status']
    if not smoke and report['status'] != 'blocked':
        report['status'] = 'blocked'
        if fingerprint(folder) != report['files_sha256']:
            raise ValueError('checkpoint changed during session')
        report['status'] = report['cardinal']['status']
    if args.mode != 'pair' or report['status'] != 'live_session_recorded':
        return
    report['status'] = 'blocked'
    for path in ('agents', 'chirpy/annotators', 'docker', 'servers', 'chirpy/core/handler.py',
                 'chirpy/core/dialog_manager.py', 'chirpy/core/callables.py'):
        if git('rev-parse', UPSTREAM + ':' + path) != git('rev-parse', RECOVERY + ':' + path):
            raise ValueError('engine mismatch at ' + path)
    report['stage'] = 'pretorius'
    report['pretorius'] = session(RECOVERY, env, False)
    if report['pretorius']['status'] == 'live_session_recorded':
        if (report['pretorius']['indices'] == report['cardinal']['indices']
                and fingerprint(folder) == report['files_sha256']):
            report['status'] = 'paired_sessions_for_review'


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('mode', choices=['smoke', 'probe', 'live', 'pair'])
    parser.add_argument('--weights', type=Path)
    parser.add_argument('--out', type=Path, required=True)
    args = parser.parse_args()
    report = dict(mode=args.mode, python=sys.version.split()[0], status='blocked',
                  quality_parity_verified=False, checkpoint_authenticity_verified=False)
    owned = []
    with args.out.open('x', encoding='utf8') as output:
        try:
            execute(args, report, owned)
        except (ValueError, RuntimeError) as exc:
            report['error'] = str(exc)
        except Exception as exc:
            report['error'] = type(exc).__name__
        finally:
            for container in reversed(owned):
                try:
                    subprocess.run(['docker', 'stop', container], check=True, timeout=30,
                                   stdout=subprocess.DEVNULL)
                except (OSError, subprocess.SubprocessError):
                    report.setdefault('cleanup_failed', []).append(container)
            json.dump(report, output, indent=2)
            output.write('\n')
    print(report['status'], args.out)
    return 2 if report['status'] in ('blocked', 'degraded') or 'cleanup_failed' in report else 0


if __name__ == '__main__':
    sys.exit(main())
