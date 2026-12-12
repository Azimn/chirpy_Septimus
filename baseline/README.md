# Cardinal baseline runner

The first target is a recorded session from the original Stanford agent with working neural inference. The [observed transcript](evidence/cardinal-smoke.json) exercises only the local engine. The agent stored its history, lost the drawing topic and missed a request to leave. A selected generator named `NEURAL_CHAT` can still produce canned text when generation fails.

The runner exports the original `agents` and `chirpy` trees at `a43f0cf3cc21c406a4acd60428d53c44c15f5947` from Git for each session. It starts the recovery candidate at `ec9ec52a54744a299877b90b6b1e1f59b88c1af2` in its own process only after a successful live Cardinal run in pair mode. Both use the same seven services and the original agent timeouts. This branch adds a separate entry point. Stanford's shell, generators, model interface and agent code remain unchanged.

## Reproduce the diagnostic

Use a normal Git clone with full history. A GitHub ZIP lacks the commits used for isolation. On Linux or WSL with Python 3.7.16, Git, a C compiler and Python headers, run from the clone root. Keep this legacy environment isolated.

```bash
python3.7 -m venv ../cardinal37
source ../cardinal37/bin/activate
python -m pip install pip==24.0 wheel==0.42.0
python -m pip install -r baseline/agent.txt
python -m pip check
python baseline/test_baseline.py
python baseline/run.py smoke --out ../cardinal-smoke.json
```

Alternatively, the following PowerShell commands package the diagnostic for Docker Desktop with Linux containers. The Docker build has not been tested here.

```powershell
git clone --branch runtime/cardinal-baseline-20261212 https://github.com/Azimn/chirpy_Septimus.git cardinal-baseline
Set-Location cardinal-baseline
New-Item -ItemType Directory -Force -Path ../cardinal-results | Out-Null
$outputDir = (Resolve-Path ../cardinal-results).Path
docker build --platform linux/amd64 -t cardinal-smoke -f baseline/agent.Dockerfile baseline
docker run --rm --network none --platform linux/amd64 --mount "type=bind,source=$PWD,target=/project,readonly" --mount "type=bind,source=$outputDir,target=/out" cardinal-smoke
Get-Content "$outputDir/cardinal-smoke.json"
```

The smoke run points service and search requests at a closed loopback port. The actual agent handles the failures. No substitute replies or fake models are injected. It uses a fixed prompt sequence, seed 101 and a fresh user store. A zero exit in this mode means the diagnostic completed. The only successful smoke label is `diagnostic_only`. Output files are created exclusively, so use a new filename or move the previous result before repeating.

## Run the original services

The published Dockerfile expects the contents of `s3://chirpycardinal/blender_distilled/`. On December 12, 2026, anonymous requests for the listing, checkpoint, options and dictionary returned HTTP 403 here. Obtain the entire original directory from a trusted archive or an authorized source. Preserve `blender_distilled.pth.checkpoint`, its `.opt` file, dictionary and tokenizer assets together. Keep model files outside the repository. The launcher records SHA-256 hashes for comparison. A matching filename or a locally computed hash alone cannot establish Stanford provenance.

Use the Linux or WSL environment above with Docker and sufficient storage for the published images. Configure the [Elasticsearch data](../wiki-es-dump/wiki-setup.md) first. The runner reads the agent's ES_HOST, ES_PORT, ES_SCHEME, ES_USER and ES_PASSWORD settings and checks that enwiki-20201201-articles, enwiki-20201201-sections and phone_doc-0520-3 are populated. The defaults target local HTTP on port 9200 with empty credentials. Keep credentials out of the repository.

```bash
python baseline/run.py live --weights /path/to/blender_distilled --out ../cardinal-live.json
python baseline/run.py pair --weights /path/to/blender_distilled --out ../paired.json
```

Pair mode reruns Cardinal first. It checks the agent, annotators, service sources, handler, dialogue manager and callable code between revisions. The repaint changes dialogue in other files, including two core files, so the complete trees differ. Both sessions use the same running services. The runner compares index counts and checkpoint hashes. It records replies, selected generators, history checks, latency, service failures and valid neural candidates. A paired recording still requires review of the actual exchanges. Neither quality parity nor checkpoint authenticity is automatically certified.

The six published support images are pinned by Linux amd64 digest. The seventh image uses the original app and remote module from Git, Stanford's ParlAI fork at `3e1d1c646733ea6fd6a1d00984ec7b8ba58a0b73`, and PyTorch 1.8.1 CPU. This is a compatibility environment with separate dependency locks for the agent and service. The CPU build may miss Cardinal's three-second neural timeout. The model directory is mounted read-only. Only containers started by this invocation are stopped during cleanup. Local ports 3100 to 3700 in increments of 100 must be free. Both dialogact_URL and dialog_act_URL are set to port 3200. The missing blenderbot_URL is assigned port 3700.

For services already running, `python baseline/run.py probe --out ../services.json` sends real POST requests to the configured URLs or local defaults. It does not launch a conversation. An HTTP 200 with an error payload, blank text, nonfinite scores or mismatched candidate counts fails the BlenderBot check. Blocked and degraded runs exit with code 2.

## Observed limits

A clean local install of the agent lock completed three eight-turn diagnostics with matching history at all 24 turns and zero valid generations on 18 requests. Nine runner tests passed. A separate clean install of the model lock loaded the custom CgenAgent class and served the original Flask app via Gunicorn. Without the options file, the loader returned None. GET and POST both returned HTTP 200, but POST reported an error. The [probe result](evidence/unloaded-service.json) correctly rejected the service. The other six endpoints were absent.

This environment had no Docker runtime or populated local Elasticsearch service. The Docker recipes, complete model load, live sessions and conversational quality remain unverified.
