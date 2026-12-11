"""Isolated first-turn regression; not a full Chirpy integration test.

Usage: python test/septimus_launch_contract.py BEFORE.py AFTER.py
Executes the actual treelet with test doubles for Chirpy boundary types.
"""
import ast
import os
import sys
from pathlib import Path
from types import SimpleNamespace
from unittest.mock import patch


def load(path):
    tree = ast.parse(Path(path).read_text(encoding='utf-8'), filename=str(path))
    tree.body = [n for n in tree.body if not (isinstance(n, ast.ImportFrom) and n.module.startswith('chirpy.'))]
    scope = dict(Treelet=object, ResponseGeneratorResult=SimpleNamespace,
                 ConditionalState=SimpleNamespace,
                 ResponsePriority=SimpleNamespace(STRONG_CONTINUE='strong'))
    exec(compile(tree, str(path), 'exec'), scope)
    return scope['FirstTurnTreelet']


def run(cls, name, pipeline, utterance):
    treelet = cls()
    state = object()
    treelet.rg = SimpleNamespace(
        get_user_attribute=lambda key, default: name if key == 'name' else default,
        handle_name_treelet=SimpleNamespace(name='handle'),
        recognized_name_treelet=SimpleNamespace(name='recognized'))
    treelet.get_state_utterance_response_types = lambda: (state, utterance, set())
    env = {} if pipeline is None else {'PIPELINE': pipeline}
    with patch.dict(os.environ, env, clear=True):
        result = treelet.get_response(priority='sentinel')
    assert result.state is state
    return result.text, (result.priority, result.needs_prompt, result.cur_entity,
                         result.conditional_state.prev_treelet_str,
                         result.conditional_state.next_treelet_str)


def main(before_path, after_path):
    before, after = load(before_path), load(after_path)
    cases = [(None, 'MAINLINE', 'hello'), (None, 'DEV', 'hello'),
             (None, None, 'hello'), ('Jay', 'MAINLINE', 'hello again'),
             ('Renée', 'DEV', 'good evening'), (None, 'MAINLINE', 'My name is not Jay'),
             (None, 'MAINLINE', 'She said "my name is Jay"'),
             (None, 'MAINLINE', 'What is the weather?')]
    for name, pipeline, utterance in cases:
        old, old_route = run(before, name, pipeline, utterance)
        new, new_route = run(after, name, pipeline, utterance)
        assert old_route == new_route == ('sentinel', False, None, 'launch_first_turn_treelet', 'recognized' if name is not None else 'handle')
        assert 'Alexa Prize Socialbot' in old and 'Alexa Prize Socialbot' not in new
        assert 'Doctor Septimus Pretorius' in new
        if name is None:
            assert 'May I ask your name?' in new and 'Are you ' not in new
        else:
            assert new.endswith('Are you {}?'.format(name))
        print('PASS', repr((name, pipeline, utterance)), '|', new)
    print('{} / {} isolated cases passed; no full-stack conversation tested.'.format(len(cases), len(cases)))


if __name__ == '__main__':
    main(*sys.argv[1:])
