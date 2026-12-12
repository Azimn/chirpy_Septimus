"""Opt-in local Chirpy neural service. No changes to the conversation engine."""
import argparse
import json
import math
import threading
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer


def parse_request(data):
    if not isinstance(data, dict):
        raise ValueError('Expected JSON object')
    history = data.get('history')
    if not isinstance(history, list) or not history or len(history) % 2 != 1 or not all(isinstance(x, str) for x in history):
        raise ValueError('history must be an odd-length list of strings')
    config = data.get('config', {})
    if not isinstance(config, dict):
        raise ValueError('config must be an object')
    prefix = data.get('prefix') or ''
    if not isinstance(prefix, str):
        raise ValueError('prefix must be a string')
    defaults = dict(num_return_sequences=10, temperature=0.7, top_k=5, top_p=0.9, min_length=20)
    unknown = set(config) - set(defaults)
    if unknown:
        raise ValueError('Unsupported config: ' + ', '.join(sorted(unknown)))
    defaults.update(config)
    for k, lo, hi in [('num_return_sequences', 1, 16), ('top_k', 0, 1000), ('min_length', 0, 80)]:
        v = defaults[k]
        if type(v) is not int or not lo <= v <= hi:
            raise ValueError('Invalid ' + k)
    for k, hi in [('temperature', 5), ('top_p', 1)]:
        v = defaults[k]
        if type(v) not in (int, float) or not 0 < v <= hi:
            raise ValueError('Invalid ' + k)
    return history, prefix, defaults


def response_payload(texts, scores):
    if len(texts) != len(scores):
        raise ValueError('Candidate and score lengths differ')
    pairs = [(text.strip(), float(score)) for text, score in zip(texts, scores)]
    pairs = [(text, score) for text, score in pairs if text and math.isfinite(score)]
    if not pairs:
        raise RuntimeError('Model returned no usable candidates')
    return {'responses': [p[0] for p in pairs], 'response_probabilities': [p[1] for p in pairs], 'error': False}


class BlenderBackend:
    def __init__(self, model_path, revision, device, local_only):
        import torch
        from transformers import AutoTokenizer, AutoModelForSeq2SeqLM
        self.torch = torch
        self.device = device
        self.tokenizer = AutoTokenizer.from_pretrained(model_path, revision=revision, local_files_only=local_only, trust_remote_code=False)
        self.model = AutoModelForSeq2SeqLM.from_pretrained(model_path, revision=revision, local_files_only=local_only, trust_remote_code=False).to(device).eval()
        self.tokenizer.truncation_side = 'left'
        self.lock = threading.Lock()

    def __call__(self, history, prefix, cfg):
        t, m, torch = self.tokenizer, self.model, self.torch
        text = (t.eos_token + ' ' + t.bos_token + ' ').join(history)
        limit = min(t.model_max_length, m.config.max_position_embeddings)
        inputs = t(text, truncation=True, max_length=limit, return_tensors='pt').to(self.device)
        prefix_ids = t.encode(prefix, add_special_tokens=False) if prefix else []
        if len(prefix_ids) > limit - 2:
            raise ValueError('Prefix exceeds decoder context')
        decoder = [m.config.decoder_start_token_id] + prefix_ids
        max_new = min(80, limit - len(decoder))
        if cfg['min_length'] > max_new:
            raise ValueError('Requested minimum exceeds model context')
        n = cfg['num_return_sequences']
        with self.lock, torch.inference_mode():
            out = m.generate(**inputs, decoder_input_ids=torch.tensor([decoder], device=self.device),
                num_beams=max(2, n), num_return_sequences=n, do_sample=True,
                temperature=cfg['temperature'], top_k=cfg['top_k'], top_p=cfg['top_p'],
                min_new_tokens=cfg['min_length'], max_new_tokens=max_new,
                return_dict_in_generate=True, output_scores=True)
        texts = t.batch_decode(out.sequences, skip_special_tokens=True)
        # Higher is better, as expected by Chirpy's likelihood ranker. These are
        # actual HF beam scores, not calibrated probabilities or ParlAI parity.
        return response_payload(texts, out.sequences_scores.tolist())


def make_handler(backend):
    class Handler(BaseHTTPRequestHandler):
        def send_json(self, status, data):
            payload = json.dumps(data, allow_nan=False).encode('utf-8')
            self.send_response(status)
            self.send_header('Content-Type', 'application/json')
            self.send_header('Content-Length', str(len(payload)))
            self.end_headers()
            self.wfile.write(payload)

        def do_GET(self):
            self.send_json(200 if self.path in ('/', '/health') else 404,
                           {'ready': True} if self.path in ('/', '/health') else {'error': True})

        def do_POST(self):
            if self.path != '/':
                self.send_json(404, {'error': True, 'message': 'Unknown path'})
                return
            try:
                size = int(self.headers.get('Content-Length', '0'))
                if not 0 < size <= 262144:
                    raise ValueError('Invalid request size')
                args = parse_request(json.loads(self.rfile.read(size)))
            except (ValueError, TypeError) as exc:
                self.send_json(400, {'error': True, 'message': str(exc)})
                return
            try:
                self.send_json(200, backend(*args))
            except Exception as exc:
                self.send_json(503, {'error': True, 'message': type(exc).__name__})
    return Handler


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument('--model', default='facebook/blenderbot-400M-distill')
    p.add_argument('--revision', required=True, help='Pinned Hugging Face revision or local model directory revision label')
    p.add_argument('--device', default='cpu')
    p.add_argument('--port', type=int, default=3700)
    p.add_argument('--local-only', action='store_true')
    a = p.parse_args()
    backend = BlenderBackend(a.model, a.revision, a.device, a.local_only)
    with ThreadingHTTPServer(('127.0.0.1', a.port), make_handler(backend)) as server:
        print('Ready on http://127.0.0.1:%d/' % a.port, flush=True)
        server.serve_forever()


if __name__ == '__main__':
    main()
