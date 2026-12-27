#!/bin/bash
# usage: run.sh script.py   (runs with the packages the test bench needs)
export SNAP_TMP="${SNAP_TMP:-/tmp/snap-type-test}"; mkdir -p "$SNAP_TMP"
exec uv run -q --python 3.12 --with skia-python --with numpy --with pillow --with fonttools --with skia-pathops python "$@"
