FROM python:3.7.16-bullseye@sha256:120a12ffc58e28ae7619cc6e551066f1d09d9d495a782c9688fae3cc0e83aac9
WORKDIR /deploy/app
COPY model.txt .
RUN python -m pip install pip==24.0 wheel==0.42.0 && python -m pip install --no-cache-dir -r model.txt && python -m pip check
RUN git clone https://github.com/stanfordnlp/chirpy-parlai-blenderbot-fork.git parlai && cd parlai && git checkout --detach 3e1d1c646733ea6fd6a1d00984ec7b8ba58a0b73 && test -s resources/banned_words.txt
ENV PYTHONPATH=/deploy/app/parlai OMP_NUM_THREADS=4 PYTHONDONTWRITEBYTECODE=1
RUN python -c "from parlai.core.loader import load_agent_module; print(load_agent_module('internal:cgen'))"
COPY app.py remote_module.py ./
CMD ["gunicorn", "app:app", "-w", "1", "-t", "400", "-b", "0.0.0.0:80"]
