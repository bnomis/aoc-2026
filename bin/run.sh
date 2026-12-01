#!/usr/bin/env bash
# shellcheck disable=1091
set -e

SCRIPT_DIR=$( cd -- "$( dirname -- "${BASH_SOURCE[0]}" )" &> /dev/null && pwd )

source "$SCRIPT_DIR"/activate.sh

PARENT_DIR="$( dirname "$SCRIPT_DIR" )"

"$PARENT_DIR"/src/aoc/run.py
