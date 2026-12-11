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
print('5 conditioning contracts passed; no model inference performed.')
