#!/usr/bin/env bash
# Deterministic unit tests for scripts under tools/. No model, no network, stdlib only.
#
#   ./tests/run.sh
set -uo pipefail
cd "$(dirname "$0")/.."

status=0
python3 tests/test_corpus_status.py || status=1
echo
python3 tests/test_check_render.py || status=1
echo
python3 tests/test_apply_thread.py || status=1
echo
python3 tests/test_check_pdf.py || status=1
echo
python3 tests/test_scaffold.py || status=1
echo
python3 tests/test_check_prep.py || status=1
echo
python3 tests/test_corpus_doctor.py || status=1

echo
if [ $status -eq 0 ]; then
  echo "tests: PASS"
else
  echo "tests: FAIL"
fi
exit $status
