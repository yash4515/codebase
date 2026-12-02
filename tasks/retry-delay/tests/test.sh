#!/usr/bin/env bash
set -uo pipefail

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
LOG_DIR="/logs/verifier"
mkdir -p "${LOG_DIR}"

# 1. Run Click's default regression suite in /app
cd /app
PYTHONPATH=/app/src python -m pytest -p no:asyncio -q > "${LOG_DIR}/regression.log" 2>&1
REG_RC=$?
cat "${LOG_DIR}/regression.log"

# 2. Run feature tests from the mounted tests directory
JUNIT_PATH="/tmp/feature-junit.xml"
rm -f "${JUNIT_PATH}"
PYTHONPATH=/app/src python -m pytest -p no:asyncio --rootdir="${SCRIPT_DIR}" -q "${SCRIPT_DIR}/test_DurationSeconds.py" --junitxml="${JUNIT_PATH}" > "${LOG_DIR}/feature.log" 2>&1
FEAT_RC=$?
cat "${LOG_DIR}/feature.log"

# 3. Compute reward:
#    - Any regression failure => 0
#    - Otherwise => fraction of fail_to_pass.json cases that passed (1 when all pass, 0 when none pass)
python - "${REG_RC}" "${FEAT_RC}" "${JUNIT_PATH}" "${SCRIPT_DIR}/fail_to_pass.json" "${LOG_DIR}/reward.txt" <<'PY'
import json
import sys
import xml.etree.ElementTree as ET
from pathlib import Path

reg_rc = int(sys.argv[1])
feat_rc = int(sys.argv[2])
junit_path = Path(sys.argv[3])
f2p_path = Path(sys.argv[4])
reward_path = Path(sys.argv[5])

expected_ids = json.loads(f2p_path.read_text(encoding="utf-8"))
total = len(expected_ids)

passed = 0
if junit_path.exists() and total > 0:
    root = ET.parse(junit_path).getroot()
    for tc in root.iter("testcase"):
        if tc.find("failure") is None and tc.find("error") is None and tc.find("skipped") is None:
            passed += 1

if reg_rc != 0:
    reward = "0"
elif feat_rc == 0 and passed >= total and total > 0:
    reward = "1"
elif passed <= 0 or total == 0:
    reward = "0"
else:
    reward = f"{min(passed, total) / total:.6f}".rstrip("0").rstrip(".")

reward_path.write_text(reward + "\n", encoding="utf-8")
print(f"Verifier summary: reg_rc={reg_rc} feat_rc={feat_rc} feature_passed={passed}/{total} reward={reward}")
PY

exit 0
