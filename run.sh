#!/usr/bin/env bash
set -eu
cd "$(dirname "$0")"
if [[ -d .local/bin ]]; then
    export PATH="$PWD/.local/bin:$PATH"
    export LD_LIBRARY_PATH="$PWD/.local/lib:$PWD/.local/lib64${LD_LIBRARY_PATH:+:$LD_LIBRARY_PATH}"
    export PYTHONPATH="$PWD/.local/python${PYTHONPATH:+:$PYTHONPATH}"
fi
if [[ $# == 0 ]]; then
    exec python3 app.py
fi
exec python3 loopback.py "$@"
