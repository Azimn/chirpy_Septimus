FROM python:3.7.16-bullseye@sha256:120a12ffc58e28ae7619cc6e551066f1d09d9d495a782c9688fae3cc0e83aac9
COPY agent.txt /tmp/agent.txt
RUN python -m pip install pip==24.0 wheel==0.42.0 && python -m pip install --no-cache-dir -r /tmp/agent.txt && python -m pip check
RUN git config --global --add safe.directory /project
WORKDIR /project
ENV PYTHONDONTWRITEBYTECODE=1
CMD ["python", "baseline/run.py", "smoke", "--out", "/out/cardinal-smoke.json"]
