"""Recover six original support services from pinned public layer contents."""
import argparse
import hashlib
import json
from pathlib import Path
import shutil
import subprocess
import sys
import tarfile
import tempfile

import requests

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent))
from runtime import IMAGES, UPSTREAM, git

TRANSFER = '5c3bf313467b86f1e1418cce9ce01e5a3e8a3309'
PACKAGES = 'usr/local/lib/python3.7/dist-packages/'
# Strip only the selected prefixes from the pinned Linux amd64 images.
LAYERS = {
    'question': [(17, PACKAGES, 'question-deps'),
                 (18, 'deploy/app/models/', 'questionclassifier/app/models')],
    'dialogact': [(16, PACKAGES, 'dialogact-deps'),
                  (17, 'deploy/app/models/', 'dialogact/app/models'),
                  (19, 'deploy/app/models/', 'dialogact/app/models')],
    'corenlp': [(18, 'deploy/', ''), (19, 'deploy/', '')],
    'stanfordnlp': [(11, 'root/stanfordnlp_resources/', 'home/stanfordnlp_resources')],
    'gpt2ed': [(17, 'deploy/app/models/', 'gpt2ed/app/models')],
    'g2p': [(11, 'root/nltk_data/', 'nltk')],
}


def sha256(path):
    digest = hashlib.sha256()
    with path.open('rb') as stream:
        for block in iter(lambda: stream.read(2 ** 20), b''):
            digest.update(block)
    return digest.hexdigest()


def download(cache, repo, kind, digest):
    target = cache / digest
    if target.exists():
        if sha256(target) != digest:
            raise ValueError('bad cache hash for ' + digest)
        return target
    token = requests.get('https://auth.docker.io/token', timeout=30, params={
        'service': 'registry.docker.io', 'scope': 'repository:' + repo + ':pull'})
    token.raise_for_status()
    headers = {'Authorization': 'Bearer ' + token.json()['token'],
               'Accept': 'application/vnd.docker.distribution.manifest.v2+json'}
    uri = 'https://registry-1.docker.io/v2/{}/{}/sha256:{}'.format(repo, kind, digest)
    with tempfile.TemporaryDirectory(dir=str(cache)) as tmp:
        part = Path(tmp) / 'download'
        with requests.get(uri, headers=headers, stream=True, timeout=90) as response:
            response.raise_for_status()
            with part.open('wb') as stream:
                for block in response.iter_content(2 ** 20):
                    stream.write(block)
        if sha256(part) != digest:
            raise ValueError('digest mismatch for ' + repo)
        part.rename(target)
    return target


def unpack(layer, prefix, dest):
    with tarfile.open(str(layer), 'r|gz') as archive:
        for entry in archive:
            if not entry.isfile() or not entry.name.startswith(prefix):
                continue
            suffix = entry.name[len(prefix):]
            if not suffix or Path(suffix).is_absolute() or '..' in Path(suffix).parts:
                raise ValueError('unexpected layer path')
            if prefix == PACKAGES and (suffix.endswith('.pyc') or suffix.startswith((
                    'torch/', 'torch-', 'torchvision', 'caffe2/', 'pip/', 'setuptools/',
                    'pkg_resources/', 'gunicorn/'))):
                continue
            target = dest / suffix
            target.parent.mkdir(parents=True, exist_ok=True)
            with archive.extractfile(entry) as src, target.open('wb') as dst:
                shutil.copyfileobj(src, dst, 2 ** 20)


def prepare(cache, work):
    cache.mkdir(parents=True, exist_ok=True)
    work.mkdir(parents=True, exist_ok=False)
    for name, specs in LAYERS.items():
        print('Preparing', name, flush=True)
        repo, digest = IMAGES[name].split('@sha256:')
        manifest = json.loads(download(cache, repo, 'manifests', digest).read_bytes())
        service = repo.split('/')[-1]
        app = work / service / 'app'
        app.mkdir(parents=True)
        for file in ['remote_module.py', 'app.py']:
            (app / file).write_bytes(git('show', UPSTREAM + ':docker/' + service + '/app/' + file))
        for i, prefix, directory in specs:
            digest = manifest['layers'][i]['digest'].split(':')[1]
            unpack(download(cache, repo, 'blobs', digest), prefix, work / directory)
    checkout = work / 'gpt2ed/app/transfer-learning-conv-ai'
    subprocess.run(['git', 'clone', 'https://github.com/abisee/transfer-learning-conv-ai.git',
                    str(checkout)], check=True)
    subprocess.run(['git', 'checkout', '--detach', TRANSFER], cwd=str(checkout), check=True)


if __name__ == '__main__':
    cli = argparse.ArgumentParser(description=__doc__)
    cli.add_argument('cache', type=Path)
    cli.add_argument('work', type=Path)
    args = cli.parse_args()
    prepare(args.cache.resolve(), args.work.resolve())
