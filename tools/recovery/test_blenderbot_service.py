import json
import threading
import unittest
from urllib.request import Request, urlopen
from urllib.error import HTTPError
from http.server import ThreadingHTTPServer
from blenderbot_service import make_handler, parse_request, response_payload


class Contract(unittest.TestCase):
    def test_defaults(self):
        history, prefix, cfg = parse_request({'history': ['Hello']})
        self.assertEqual(history, ['Hello'])
        self.assertEqual(prefix, '')
        self.assertEqual(cfg['num_return_sequences'], 10)

    def test_alignment(self):
        out = response_payload(['one', ' ', 'two'], [-1, -2, -3])
        self.assertEqual(out['responses'], ['one', 'two'])
        self.assertEqual(out['response_probabilities'], [-1, -3])

    def test_invalid(self):
        for value in ({}, {'history': ['a','b']}, {'history':['a'],'config':{'top_p':2}}, {'history':['a'],'config':{'unknown':1}}, {'history':['a'],'prefix':42}):
            with self.subTest(value=value), self.assertRaises(ValueError):
                parse_request(value)

    def test_empty_and_misaligned(self):
        for texts, scores in [([' '], [0]), (['a'], [float('nan')]), (['a'], [])]:
            with self.assertRaises((ValueError, RuntimeError)):
                response_payload(texts, scores)

    def test_http(self):
        seen = []
        def double(history, prefix, config):
            seen.append((history, prefix, config))
            if history[-1] == 'fail':
                raise RuntimeError('test failure')
            return response_payload(['candidate one', 'candidate two'], [-0.1, -0.2])
        server = ThreadingHTTPServer(('127.0.0.1', 0), make_handler(double))
        thread = threading.Thread(target=server.serve_forever, daemon=True)
        thread.start()
        url = 'http://127.0.0.1:%d/' % server.server_port
        def post(data):
            return json.load(urlopen(Request(url, data=json.dumps(data).encode(), headers={'Content-Type':'application/json'}), timeout=5))
        try:
            self.assertTrue(json.load(urlopen(url+'health'))['ready'])
            history = ['I grow orchids.', 'Which sort?', 'Dendrobiums.']
            out = post({'history':history,'prefix':'I think','config':{'num_return_sequences':2}})
            self.assertEqual(seen[-1][0:2], (history, 'I think'))
            self.assertEqual(seen[-1][2]['num_return_sequences'], 2)
            self.assertEqual(len(out['responses']), len(out['response_probabilities']))
            for data, status in [({'history':['a','b']},400), ({'history':['fail']},503)]:
                with self.assertRaises(HTTPError) as exc:
                    post(data)
                self.assertEqual(exc.exception.code, status)
                self.assertTrue(json.load(exc.exception)['error'])
        finally:
            server.shutdown(); server.server_close(); thread.join()

if __name__ == '__main__':
    unittest.main()
