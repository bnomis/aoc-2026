#!/usr/bin/env bash
# shellcheck disable=SC1091
set -e

ROOT_BIN_DIR=$( cd -- "$( dirname -- "${BASH_SOURCE[0]}" )" &> /dev/null && pwd )
ROOT_DIR="$( dirname "$ROOT_BIN_DIR" )"

source "$ROOT_DIR/.venv/bin/activate"

if [ -z ${PYTHONPATH+x} ]; then
    export PYTHONPATH=$ROOT_DIR/src
else
    export PYTHONPATH=$ROOT_DIR/src:$PYTHONPATH
fi
