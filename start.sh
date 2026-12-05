#!/bin/bash
set -eu
cd "$(dirname "$0")"

if [ ! -x .venv/bin/python ]; then
    echo "Missing .venv. Follow the setup instructions in README.md." >&2
    exit 1
fi

if [ ! -d "$HOME/e-Paper/RaspberryPi_JetsonNano/python/lib/waveshare_epd" ]; then
    echo "Waveshare driver missing. Follow the display setup in README.md." >&2
    exit 1
fi

export PYTHONPATH="$HOME/e-Paper/RaspberryPi_JetsonNano/python/lib${PYTHONPATH:+:$PYTHONPATH}"
.venv/bin/python app.py &
api_pid=$!
trap 'kill "$api_pid" 2>/dev/null || true; wait "$api_pid" 2>/dev/null || true' EXIT
.venv/bin/python display_controller.py
