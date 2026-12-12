"""Plumbing tests only. These fixtures never go into an agent session."""
import argparse
from pathlib import Path
import tempfile
import unittest
from unittest.mock import patch

import run
import runtime


class BaselineTests(unittest.TestCase):
    def test_config(self):
        env = {}
        runtime.configure(env)
        self.assertEqual(env['blenderbot_URL'], 'http://127.0.0.1:3700')
        self.assertEqual(env['dialogact_URL'], 'http://127.0.0.1:3200')
        self.assertEqual(env['dialogact_URL'], env['dialog_act_URL'])
        self.assertEqual(set(runtime.IMAGES), set(runtime.MANAGED) - {'blenderbot'})

    def test_entity_linker(self):
        env = {}
        runtime.configure(env)
        self.assertEqual(env['entitylinker_URL'], 'http://127.0.0.1:4086')
        self.assertFalse(runtime.valid('entitylinker', {'result': []}))
        self.assertFalse(runtime.valid('entitylinker', {'result': [['Paris', 1.0]]}))
        self.assertFalse(runtime.valid('entitylinker', {'is_question': False, 'question_prob': 0}))
        self.assertTrue(runtime.valid('entitylinker', {'result': [['Paris', 0.9, 'paris']]}))

    @patch('runtime.subprocess.check_output', side_effect=['sha256:chosen', 'created'])
    def test_local_linker(self, command):
        owned, env = [], {}
        self.assertEqual(runtime.start_entity_linker('local-image', env, owned), 'sha256:chosen')
        self.assertEqual(owned, ['created'])
        self.assertEqual(env['entitylinker_URL'], 'http://127.0.0.1:4086')
        self.assertEqual(command.call_args[0][0][-2:], ['127.0.0.1:4086:80', 'sha256:chosen'])

    def test_smoke_isolation(self):
        env = dict(dialog_act_URL='https://invalid.example', ES_HOST='invalid.example')
        runtime.configure(env, smoke=True)
        self.assertEqual(env['ES_HOST'], '127.0.0.1')
        self.assertTrue(all(env[name + '_URL'] == 'http://127.0.0.1:1' for name in runtime.PROBES))

    def test_remote_alias(self):
        env = {'dialog_act_URL': 'http://localhost:1200'}
        runtime.configure(env)
        self.assertEqual(env['dialogact_URL'], 'http://localhost:1200')

    def test_bad_model_responses(self):
        for data in (None, {}, {'error': True, 'message': 'NoneType'},
                     {'responses': ['X'], 'response_probabilities': []},
                     {'responses': [' '], 'response_probabilities': [0]},
                     {'responses': ['X'], 'response_probabilities': [True]},
                     {'responses': ['X'], 'response_probabilities': [float('nan')]},
                     {'responses': ['X'], 'response_probabilities': [float('inf')]}):
            self.assertFalse(runtime.valid('blenderbot', data))

    def test_valid_model_response(self):
        self.assertTrue(runtime.valid('blenderbot', dict(responses=['X'], response_probabilities=[-1.5])))

    def test_weights(self):
        with tempfile.TemporaryDirectory() as tmp:
            folder = Path(tmp)
            (folder / runtime.MODEL).write_bytes(b'fixture')
            with self.assertRaises(ValueError):
                runtime.fingerprint(folder)
            (folder / (runtime.MODEL + '.opt')).write_text('{}')
            before = runtime.fingerprint(folder)
            (folder / runtime.MODEL).write_bytes(b'changed')
            self.assertNotEqual(before, runtime.fingerprint(folder))

    def test_identical_service_source(self):
        self.assertEqual(runtime.git('rev-parse', runtime.UPSTREAM + ':docker'),
                         runtime.git('rev-parse', runtime.RECOVERY + ':docker'))

    @patch('runtime.build_model')
    @patch('runtime.subprocess.check_output', side_effect=[str(i).encode() for i in range(7)])
    def test_seven_loopback_containers(self, command, build):
        ids, env = [], {}
        runtime.start(Path('/models'), env, ids)
        self.assertEqual(len(ids), 7)
        model_args = command.call_args[0][0]
        self.assertIn('127.0.0.1:3700:80', model_args)
        self.assertIn('type=bind,source=/models,target=/deploy/app/blender_distilled,readonly', model_args)
        self.assertEqual(env['dialog_act_URL'], env['dialogact_URL'])

    @patch('run.shutil.which', return_value='docker')
    @patch('run.start')
    @patch('run.fingerprint', return_value={})
    @patch('run.check_services')
    @patch('run.session')
    def test_pair_gate(self, session, check, fingerprint, start, which):
        args = argparse.Namespace(weights=Path('.'), mode='pair')
        check.return_value = {'blenderbot': {'ok': False}}
        run.execute(args, {}, [])
        session.assert_not_called()
        check.return_value = {name: {'ok': True} for name in runtime.PROBES}
        session.return_value = {'status': 'degraded'}
        run.execute(args, {}, [])
        self.assertEqual(session.call_count, 1)
        self.assertEqual(session.call_args[0][0], runtime.UPSTREAM)
        session.reset_mock()
        session.return_value = {'status': 'live_session_recorded', 'indices': {}}
        report = {}
        run.execute(args, report, [])
        self.assertEqual([c[0][0] for c in session.call_args_list], [runtime.UPSTREAM, runtime.RECOVERY])
        self.assertEqual(report['status'], 'paired_sessions_for_review')


if __name__ == '__main__':
    unittest.main()
