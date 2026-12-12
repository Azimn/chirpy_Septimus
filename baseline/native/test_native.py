import io
from pathlib import Path
import tarfile
import tempfile
import unittest

import prepare


class NativeTests(unittest.TestCase):
    def test_only_support_models(self):
        self.assertEqual(set(prepare.LAYERS), set(prepare.IMAGES))
        self.assertNotIn('blenderbot', prepare.LAYERS)

    def test_bad_digest(self):
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp)
            (path / ('0' * 64)).write_bytes(b'bad')
            with self.assertRaises(ValueError):
                prepare.download(path, 'unused', 'blobs', '0' * 64)

    def test_extract_only_regular_files_in_prefix(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            layer = root / 'test.tar.gz'
            with tarfile.open(str(layer), 'w:gz') as stream:
                for name in ['deploy/app/test', 'outside', 'deploy/app/../escape']:
                    item = tarfile.TarInfo(name)
                    item.size = 2
                    stream.addfile(item, io.BytesIO(b'ok'))
            with self.assertRaises(ValueError):
                prepare.unpack(layer, 'deploy/app/', root / 'out')
            self.assertEqual((root / 'out/test').read_bytes(), b'ok')
            self.assertFalse((root / 'escape').exists())
            self.assertFalse((root / 'out/outside').exists())


if __name__ == '__main__':
    unittest.main()
