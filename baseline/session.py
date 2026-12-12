"""One fresh process, one pinned LocalAgent, one fixed conversation."""
import ast
import collections
import json
import logging
import os
from pathlib import Path
import random
import sys
import time

from runtime import INDICES, valid

sys.path.insert(0, os.environ['CHIRPY_HOME'])
from agents.local_agent import LocalAgent
from chirpy.core.logging_utils import LoggerSettings, setup_logger
from chirpy.core.util import get_elasticsearch

TURNS = ['', 'yes', 'my name is sam', 'i have been learning to draw',
         'mostly trees in my garden', 'i need to go', 'yes', 'stop']


class Evidence(logging.Handler):
    """Read normal runtime logs. Never change model calls, outcomes or timeouts."""
    def __init__(self):
        super().__init__()
        self.failures = collections.Counter()
        self.beams = []
        self.remote_errors = collections.Counter()

    def emit(self, record):
        if record.levelno < logging.WARNING and not str(record.msg).startswith('Received this from BlenderBot'):
            return
        msg = record.getMessage()
        if msg.startswith('RemoteCallable encountered an error when running '):
            self.remote_errors[msg.split()[6]] += 1
        prefix = 'Received this from BlenderBot remote module: '
        if msg.startswith(prefix):
            try:
                data = ast.literal_eval(msg[len(prefix):])
                if valid('blenderbot', data):
                    self.beams.append(len(data['responses']))
                else:
                    self.failures['invalid beams'] += 1
            except (ValueError, SyntaxError):
                self.failures['unreadable beams'] += 1
        if record.levelno >= logging.ERROR or (
                record.levelno >= logging.WARNING and
                any(word in msg.lower() for word in ('timed out', 'using default response',
                                                      'returning empty list', 'timeout in'))):
            self.failures[record.filename + '#' + str(record.lineno)] += 1


def check_indices():
    client = get_elasticsearch()
    try:
        result = {}
        for name in INDICES:
            counts = client.count(index=name, request_timeout=5)
            if counts['_shards']['failed'] or counts['count'] < 1:
                raise ValueError('empty or unavailable index')
            result[name] = counts['count']
        return result
    finally:
        client.transport.close()


def run(report, smoke):
    random.seed(101)
    setup_logger(LoggerSettings(logging.CRITICAL, False, None, None, True, False, True))
    evidence = Evidence()
    logging.getLogger('chirpylogger').addHandler(evidence)
    if not smoke:
        report['stage'] = 'Elasticsearch index counts'
        report['indices'] = check_indices()
    report['stage'] = 'LocalAgent'
    agent = LocalAgent()
    from chirpy.annotators.blenderbot import BlenderBot, CACHE, MAX_HISTORY_UTTERANCES
    inspector = BlenderBot(None)
    history = []
    expected = []
    for i, text in enumerate(TURNS):
        if text and text != 'stop':
            window = history[-MAX_HISTORY_UTTERANCES - 1:] + [text]
            expected.append(tuple(inspector.edit_history_for_remote(window)))
        before = time.monotonic()
        reply, state = agent.process_utterance(text)
        end = state['should_end_session']
        row = dict(turn=i, user=text, response=reply, end=end,
                   closing_probability=(state.get('dialogact') or {}).get('probdist', {}).get('closing'),
                   generator=state.get('selected_response_rg'),
                   prompt=state.get('selected_prompt_rg'),
                   history_matches=state.get('history') == history and state['turn_num'] == i,
                   elapsed_ms=round((time.monotonic() - before) * 1000))
        report['turns'].append(row)
        if not row['history_matches'] or (not end and not (reply and reply.strip())):
            raise RuntimeError('invalid agent state')
        history.extend([text, reply])
        if end:
            break
    # The annotator may finish after the response generator. Wait for observation
    # only after the session has ended, without changing any agent timeouts.

    def covered():
        return {tuple(ast.literal_eval(k)['history']) for k, v in list(CACHE.items())
                if valid('blenderbot', v)}

    if not smoke:
        for _ in range(40):
            if set(expected).issubset(covered()):
                break
            time.sleep(0.1)
    actual = covered()
    report.update(failures=dict(evidence.failures), beam_counts=evidence.beams,
                  remote_errors=dict(evidence.remote_errors),
                  model_requests=len(CACHE), turns_with_beams=sum(t in actual for t in expected))
    if len(report['turns']) < 6 or not end:
        raise RuntimeError('incomplete conversation')
    if smoke:
        report['status'] = 'diagnostic_only'
    elif (not evidence.failures and set(expected).issubset(actual) and evidence.beams
          and all(valid('blenderbot', value) for value in CACHE.values())):
        report['status'] = 'live_session_recorded'
    else:
        report['status'] = 'degraded'


if __name__ == '__main__':
    report = dict(turns=[], status='blocked')
    try:
        run(report, sys.argv[1] == 'smoke')
    except Exception as exc:
        report['exception'] = type(exc).__name__
    Path(sys.argv[2]).write_text(json.dumps(report), encoding='utf8')
