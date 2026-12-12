# Cardinal baseline runner

The first target is a recorded session from the original Stanford agent with working neural inference. The [observed transcript](evidence/cardinal-smoke.json) exercises only the local engine. The agent stored its history, lost the drawing topic and missed a request to leave. A selected generator named `NEURAL_CHAT` can still produce canned text when generation fails.

The runner exports the original `agents` and `chirpy` trees at `a43f0cf3cc21c406a4acd60428d53c44c15f5947` from Git for each session. It starts the recovery candidate at `ec9ec52a54744a299877b90b6b1e1f59b88c1af2` in its own process only after a successful live Cardinal run in pair mode. Both use the same eight service endpoints and the original agent timeouts. This branch adds a separate entry point. Stanford's shell, generators, model interface and agent code remain unchanged.

## Recover service assets

The [native Linux runner](native/README.md) restores the six supporting services from verified public image layers without Docker. This is the next test after the isolated smoke run.

Stanford's [registry migration record](https://github.com/stanfordnlp/chirpycardinal/issues/61#issuecomment-1350392377) names the original image as `stanfordoval.azurecr.io/chirpy/blenderbot:latest`. The registry returned HTTP 401 for anonymous access. Its [ParlAI fork](https://github.com/stanfordnlp/chirpy-parlai-blenderbot-fork/tree/3e1d1c646733ea6fd6a1d00984ec7b8ba58a0b73) contains the custom agent and training code. We found no trained checkpoint in that checkout.

If a trusted local copy of the image is available, the following command inspects its image ID, creates a stopped container, copies the checkpoint directory and removes the temporary container. It does not run the image or attempt a registry login. The destination must be new. Check the reported hashes against the source archive before treating the weights as authentic. Image extraction has been tested with simulated Docker operations only.

```bash
python baseline/recover_image.py stanfordoval.azurecr.io/chirpy/blenderbot:latest ../blender_distilled
```

The same migration record identifies `stanfordoval.azurecr.io/chirpy/entitylinker:20210107`. Both that image and the BlenderBot image required authorization when checked. The entity linker is a distinct dependency from Elasticsearch. The live runner now checks an actual context and span request and requires a scored result for Paris. Set `entitylinker_URL` to an authorized original service, defaulting to port 4086 as in the upstream remote agent. Alternatively, set `CARDINAL_ENTITYLINKER_IMAGE` to a trusted, already local image serving HTTP on container port 80. The runner records its image ID and manages its lifetime. This launch path has only been tested with simulated Docker calls.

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

A clean local install of the agent lock completed three eight-turn diagnostics with matching history at all 24 turns and zero valid generations on 18 requests. Nine runner tests passed. A separate clean install of the model lock loaded the custom CgenAgent class and served the original Flask app via Gunicorn. Without the options file, the loader returned None. GET and POST both returned HTTP 200, but POST reported an error. The [probe result](evidence/unloaded-service.json) correctly rejected the service. The six original supporting endpoints were absent during that initial smoke test.

This environment had no Docker runtime or populated local Elasticsearch service. The Docker recipes, complete BlenderBot load, full baseline and conversational quality remain unverified.

## Recovered support run

The [support transcript and service responses](evidence/cardinal-support.json) record a second stage of recovery. All six independent service requests returned usable results. Five services remained online for the session. GPT2ED ran separately because the upstream local agent does not register it.

Two eight-turn sessions preserved every history check. In the recorded session the remote call error count dropped from 33 in the [disconnected run](evidence/cardinal-smoke.json) to 9. The nine remaining failures were six BlenderBot calls and three neural entity linker calls. Five Elasticsearch failures were logged separately. Other upstream errors remain visible in the report.

The dialogue act classifier assigned a closing probability of 0.297 to “i need to go” in this context. The original closing generator checks for a value above 0.85 or a matching template. The agent selected FALLBACK. The explicit “stop” ended the session. We preserved the original behavior to keep the baseline comparable.
