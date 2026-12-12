"""Copy the original checkpoint from an authorized local image without running it."""
import argparse
import json
from pathlib import Path
import subprocess
import tempfile

from runtime import MODEL, fingerprint


def recover(image, output):
    if output.exists() or output.is_symlink():
        raise FileExistsError(output)
    image_id = subprocess.check_output(
        ['docker', 'image', 'inspect', '--format', '{{.Id}}', image], text=True).strip()
    with tempfile.TemporaryDirectory(dir=str(output.parent)) as tmp:
        folder = Path(tmp) / 'blender_distilled'
        container = subprocess.check_output(['docker', 'create', image_id], text=True).strip()
        try:
            subprocess.run(['docker', 'cp', container + ':/deploy/app/blender_distilled',
                            str(folder)], check=True)
        finally:
            subprocess.run(['docker', 'rm', '-v', container], check=True, stdout=subprocess.DEVNULL)
        if folder.is_symlink() or not folder.is_dir():
            raise ValueError('missing self-contained model directory')
        hashes = fingerprint(folder)
        dictionary = MODEL + '.dict'
        if dictionary not in hashes or not (folder / dictionary).stat().st_size:
            raise ValueError('missing or empty dictionary')
        folder.rename(output)
    return {'source_image_id': image_id, 'files_sha256': hashes,
            'checkpoint_authenticity_verified': False}


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('image', help='Trusted local image ID or name')
    parser.add_argument('destination', type=Path, help='New directory outside the repository')
    args = parser.parse_args()
    print(json.dumps(recover(args.image, args.destination), indent=2))
