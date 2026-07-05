#!/bin/bash
# Harbor verifier: run the test suite, emit a CTRF report, and write the reward.
# pytest + pytest-json-ctrf are baked into the environment image (environment/Dockerfile).
# Note: no `set -e` here -- a failing test suite must still write reward 0.
set -uo pipefail

mkdir -p /logs/verifier

pytest /tests/test_outputs.py -rA --ctrf /logs/verifier/ctrf.json
status=$?

if [ "$status" -eq 0 ]; then
  echo 1 > /logs/verifier/reward.txt
else
  echo 0 > /logs/verifier/reward.txt
fi

exit 0
