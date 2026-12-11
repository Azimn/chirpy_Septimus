"""Run without loading the BlenderBot checkpoint: python test/septimus_persona_contract.py."""
import ast
import os
from pathlib import Path
from unittest.mock import patch

source = Path(__file__).resolve().parents[1] / 'docker/blenderbot/app/remote_module.py'
tree = ast.parse(source.read_text())
nodes = [n for n in tree.body if
         (isinstance(n, ast.FunctionDef) and n.name == 'conditioned_history') or
         (isinstance(n, ast.Assign) and any(isinstance(t, ast.Name) and t.id == 'SEPTIMUS_EXAMPLE' for t in n.targets))]
scope = {'os': os}
exec(compile(ast.Module(body=nodes, type_ignores=[]), str(source), 'exec'), scope)
condition = scope['conditioned_history']
examples = scope['SEPTIMUS_EXAMPLE']
cases = [['Who are you?'], ['Who are you?', 'A scientist.', 'What do you study?'],
         ['I am not Pretorius.'], ['She said "I am Pretorius".'], ['What is the weather?']]
for history in cases:
    original = history[:]
    with patch.dict(os.environ, {}, clear=True):
        assert condition(history) == original
    with patch.dict(os.environ, {'SEPTIMUS_PERSONA_EXPERIMENT': '1'}):
        result = condition(history)
        assert result == list(examples) + original
        assert len(result) % 2 == 1
        assert result[-1] == original[-1]
    assert history == original
    print('PASS', repr(history))
# Exercise the actual service handler with a recording agent, not a model.
from types import SimpleNamespace
from itertools import zip_longest
handler = next(n for n in tree.body if isinstance(n, ast.FunctionDef) and n.name == 'handle_message')
class RecordingAgent:
    def __init__(self):
        self.opt = {}
        self.history = SimpleNamespace(add_reply=lambda text: self.events.append(('bot', text)))
    def reset(self):
        self.events = []
    def observe(self, message):
        self.events.append(('user', message['text']))
    def act(self, prefix_text=None):
        self.prefix = prefix_text
        return {'beam_texts': [('candidate one', -1.0), ('candidate two', -2.0)]}

agent = RecordingAgent()
scope.update(blender_agent=agent, zip_longest=zip_longest, update_config=lambda config: config)
exec(compile(ast.Module(body=[handler], type_ignores=[]), str(source), 'exec'), scope)
for history in cases:
    for enabled in ('0', '1'):
        with patch.dict(os.environ, {'SEPTIMUS_PERSONA_EXPERIMENT': enabled}):
            output = scope['handle_message']({'history': history, 'prefix': 'Well', 'config': {'temperature': 0.5}})
        expected = (list(examples) if enabled == '1' else []) + history
        assert agent.events == [('user' if i % 2 == 0 else 'bot', value) for i, value in enumerate(expected)]
        assert agent.prefix == 'Well'
        assert agent.opt['temperature'] == 0.5
        assert output == {'responses': ('candidate one', 'candidate two'), 'response_probabilities': (-1.0, -2.0)}
print('5 conditioning and 10 service-boundary contracts passed; no model inference performed.')
