"""Simulated Docker operations. No weights are loaded here."""
from pathlib import Path
import tempfile
import unittest
from unittest.mock import patch

from recover_image import MODEL, recover


class ImageImportTests(unittest.TestCase):
    def trial(self, include_dictionary):
        with tempfile.TemporaryDirectory() as tmp:
            dest = Path(tmp) / 'blender_distilled'

            def docker(command, **kwargs):
                if command[1] == 'cp':
                    target = Path(command[-1])
                    target.mkdir()
                    for suffix in (['', '.opt', '.dict'] if include_dictionary else ['', '.opt']):
                        (target / (MODEL + suffix)).write_bytes(b'fixture')

            with patch('recover_image.subprocess.check_output', side_effect=['sha256:fixture', 'created']), \
                 patch('recover_image.subprocess.run', side_effect=docker) as command:
                if include_dictionary:
                    receipt = recover('test', dest)
                    self.assertEqual(len(receipt['files_sha256']), 3)
                    self.assertFalse(receipt['checkpoint_authenticity_verified'])
                    with self.assertRaises(FileExistsError):
                        recover('test', dest)
                else:
                    with self.assertRaises(ValueError):
                        recover('test', dest)
                    self.assertFalse(dest.exists())
                self.assertEqual(command.call_args[0][0], ['docker', 'rm', '-v', 'created'])

    def test_complete_copy(self):
        self.trial(True)

    def test_missing_dictionary(self):
        self.trial(False)


if __name__ == '__main__':
    unittest.main()
