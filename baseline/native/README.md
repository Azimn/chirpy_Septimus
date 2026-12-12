# Run Cardinal's six supporting services on Linux without Docker

This is an isolated recovery diagnostic. It uses Stanford's original support weights and the application code from the pinned upstream commit. It never routes a missing BlenderBot request to GPT2ED. The diagnostic disconnects BlenderBot, the neural entity linker and Elasticsearch, runs Cardinal only, and cannot report a qualified baseline.

## Reproduce the run

Use a full Git clone on Linux x86-64 or WSL2 with Python 3.7.16, Python headers, a C compiler, Java and Git. Run in an isolated development environment with local ports 3100 through 3600 in increments of 100 and port 9000 free. CoreNLP may listen on all interfaces on port 9000. Use a host or network namespace where that port is private. Allow space for about 6.1 GiB of compressed layers, 4.1 GiB of extracted resources and the Python environments. The preparation script creates a new services directory and reuses verified cached downloads. Keep the working directory outside the checkout.

```bash
root="$HOME/cardinal-support"
bash baseline/native/bootstrap.sh "$root"
"$root/test37/bin/python" baseline/native/support.py "$root/services" "$root" --out "$root/session.json"
```

The second command is the one-time setup. Repeat the last command with a fresh report filename. The original components write service logs inside the services directory. The fixed test inputs use a fictional name. Each agent run starts in a fresh process. The services stop when the diagnostic finishes.

## What runs

The downloader resolves the pinned public image manifests in [images.json](../images.json), verifies each selected layer against its SHA-256 digest, then extracts only regular files under the selected prefixes. It does not run the original container startup scripts. Classifier packages come from the published layers with CPU PyTorch 1.7.0 in an isolated Python environment. The Stanford parser uses its original PyTorch 1.5.0 version because 1.8.1 failed on a tensor index operation. The agent and pronunciation service share another environment. GPT2ED uses the pinned transfer-learning checkout and Transformers 2.3.0 with CPU PyTorch 1.8.1.

GPT2ED receives a real independent request and then shuts down to conserve memory. Stanford's LocalAgent does not register that generator. The other five services start sequentially, each must return the expected structure before the next starts, and all five remain available during the agent run. CoreNLP uses a 4 GiB Java heap and serial garbage collection. The original agent timeouts and reply selection are unchanged.

The report includes the independent service results, actual agent messages, routing, turn timings, and history checks. Missing BlenderBot and search results still affect the conversation. A service response alone does not prove that a reply used that service.
