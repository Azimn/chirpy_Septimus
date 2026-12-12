#!/usr/bin/env bash
# Build isolated Python environments and restore the original support assets.
set -euo pipefail
base="$(cd "$(dirname "$0")" && pwd)"
root="${1:?Supply a dedicated working directory outside the repository}"
mkdir -p "$root"
root="$(cd "$root" && pwd)"
python37="${PYTHON37:-python3.7}"
"$python37" -c 'import sys; assert sys.version_info[:2] == (3, 7)'
setup_env() {
    local dest="$root/$1"
    "$python37" -m venv "$dest"
    "$dest/bin/python" -m pip install pip==24.0 wheel==0.42.0
    "$dest/bin/python" -m pip install -r "$2"
    "$dest/bin/python" -m pip check
}
setup_env test37 "$base/../agent.txt"
"$root/test37/bin/python" -m pip install gunicorn==19.7.1
setup_env model37 "$base/gpt2ed.txt"
setup_env cls37 "$base/classifier.txt"
setup_env stan37 "$base/stanford.txt"
"$root/test37/bin/python" "$base/prepare.py" "$root/layers" "$root/services"
