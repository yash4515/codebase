#!/usr/bin/env bash
set -euo pipefail

tests_dir="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
logs=/logs/verifier
mkdir -p "$logs"
rm -f "$logs"/{reward.txt,reward.json,regression.json,feature.json}
export PYTHONPATH="$tests_dir:/app/src" PYTEST_DISABLE_PLUGIN_AUTOLOAD=1
cd /app

run_suite() {
    local name=$1 rc=0
    shift
    python -m pytest -q -p harbor_cases --case-report="$logs/$name.json" "$@" > "$logs/$name.log" 2>&1 || rc=$?
    cat "$logs/$name.log"
    if (( rc > 1 )); then
        echo "$name pytest runner exited with status $rc" >&2
        return "$rc"
    fi
}

run_suite regression
run_suite feature --rootdir="$tests_dir" "$tests_dir/test_ColumnProjection.py"
python "$tests_dir/score.py" "$logs"
