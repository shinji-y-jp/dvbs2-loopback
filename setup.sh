#!/usr/bin/env bash
# Debian/Ubuntu. Only apt changes system packages. Keep the modem in this directory.
set -euo pipefail
cd "$(dirname "$0")"
if ! command -v ffplay >/dev/null || ! python3 -c 'import tkinter' 2>/dev/null || ! command -v ffmpeg >/dev/null; then
    sudo apt update
    sudo apt install ffmpeg python3-tk
fi
if dvbs2-tx --help >/dev/null 2>&1 && dvbs2-rx --help >/dev/null 2>&1; then
    exec ./run.sh --self-test
fi
if [[ -x .local/bin/dvbs2-rx && -x .local/bin/dvbs2-tx ]]; then
    exec ./run.sh --self-test
fi
sudo apt update
sudo apt install build-essential git cmake pkg-config gnuradio gnuradio-dev \
    python3-dev python3-numpy python3-scipy python3-pyqt5 python3-packaging \
    python3-mako python3-yaml pybind11-dev libboost-test-dev libsndfile1-dev \
    libspdlog-dev libfftw3-dev libgmp-dev doxygen graphviz
mkdir -p .build
if [[ ! -d .build/source ]]; then
    git clone https://github.com/igorauad/gr-dvbs2rx.git .build/source
fi
git -C .build/source checkout --detach 130c31576cfeebb1a5842b24ccaf4a561b6a9990
git -C .build/source submodule update --init --recursive
cmake -S .build/source -B .build/modem -DCMAKE_INSTALL_PREFIX="$PWD/.local" \
    -DGR_PYTHON_DIR=python -DPYTHON_EXECUTABLE=/usr/bin/python3 \
    -DCMAKE_BUILD_TYPE=Release -DDEBUG_LOGS=ON -DCMAKE_POLICY_VERSION_MINIMUM=3.5
cmake --build .build/modem --parallel "${JOBS:-2}"
cmake --install .build/modem
# GNU Radio releases differ in their default Python installation path.
mod=$(find "$PWD/.local" -path '*/gnuradio/dvbs2rx/__init__.py' -print -quit)
test -n "$mod"
if [[ ! -e .local/python/gnuradio ]]; then
    mkdir -p .local/python
    ln -s "${mod%/dvbs2rx/__init__.py}" .local/python/gnuradio
fi
exec ./run.sh --self-test
