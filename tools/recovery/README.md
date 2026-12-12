# Public BlenderBot recovery candidate

This is an opt-in external service, not a new conversation engine or a validated Pretorius release. It can be used with the original Cardinal and the recovery branch through the same existing blenderbot_URL setting. Do not enable experimental persona conditioning.

## Run

In a separate Python 3.10 or 3.11 virtual environment, install PyTorch 2.6 or later (CUDA build appropriate for the host, or CPU) and transformers==4.53.2. These dependency versions are proposed, not exercised on this executor.

Run from this directory:
    python -m unittest -v test_blenderbot_service.py
    python blenderbot_service.py --revision 2ebb89337d0a0242dc60ef4a0f019577fbb09a8b --device cuda

Use --device cpu if necessary. First startup downloads public model files; --local-only requires an existing complete cache. The revision is a documented public model repository revision; actual weight retrieval remains unverified. Run on the same host as Chirpy, or configure the network intentionally. The service binds only to loopback. In the Chirpy process environment set blenderbot_URL=http://127.0.0.1:3700/ before starting the original shell agent. Do not replace or change the agent, ranking, classifier, routing or decoding settings in the engine.

Before starting Chirpy, POST an odd-length history list and config to the endpoint, and check responses and response_probabilities are nonempty and aligned. Try an explicit prefix and a multi-turn history. Record model revision, actual downloaded file hashes, device, Python/PyTorch/Transformers versions, latency and exact outputs. The default request asks for ten candidates; confirm latency fits the original agent timeouts.

## Evidence

Five unittest methods passed locally, including a real loopback HTTP request with a test-double backend, aligned candidate and score filtering, request validation, and explicit HTTP error cases. Both Python files compile. The GitHub service and test blobs match the local tested files. Real model initialization failed with ModuleNotFoundError: No module named 'transformers'; GitHub and Hugging Face DNS lookups failed and no Docker executable was present.

HF beam sampling is not the original ParlAI delayed beam decoder. The 128-token model context, candidate diversity, prefix behavior, likelihood calibration, inference speed, and output quality need real inference qualification. The response_probabilities field holds model-derived beam scores, not calibrated probabilities. No conversational parity is claimed.

## Remaining runtime work

REL needs its mention-disambiguation compatibility adapter and actual model data. Elasticsearch needs the original article/section mappings and populated Wikipedia/Wikidata data; use a small representative smoke corpus only for startup tests and never present it as full knowledge coverage. The six original supporting modules and their dependencies must also be available. Use the same external services and exact versions for unmodified Cardinal and the recovery candidate; keep the original upstream reference a43f0cf3cc21c406a4acd60428d53c44c15f5947 and recovery parent 251d71d9b14eb9f9140e24aff991c4c56a2b895c pinned. There is no verified non-regressing Pretorius baseline yet. Do not merge PR #1 or PR #2 or promote this candidate before actual paired multi-turn comparisons. No new character development until recovery is qualified.

Reference: https://huggingface.co/facebook/blenderbot-400M-distill and https://huggingface.co/docs/transformers/v4.29.0/en/model_doc/blenderbot .
