# Validation Report: `worker-port-span` (`click.PortSpan`)

- **Generated (UTC):** 2026-12-03T09:52:38Z
- **Click Version / Commit:** `8.5.1` (`cf19179e8e2fd54c601378cec9e0d21bb12b6fb1`)
- **Solution Patch Present:** `True`
- **Overall Status:** **PASSED**

## Check Summary

| Check | Status | Exit Code | Summary |
| --- | --- | --- | --- |
| Pre-patch feature tests | `FAIL_AS_EXPECTED` | `1` | 23 failed in 0.11s |
| Post-patch feature tests | `PASS` | `0` | 23 passed in 0.05s |
| Click regression suite | `PASS` | `0` | 2351 passed, 107 skipped, 31000 deselected, 1 xfailed in 7.39s |

## Recorded Outputs

### 1. Pre-patch Feature Tests (Baseline)
Command: `PYTHONPATH=<click>/src python -m pytest -p no:asyncio --tb=line -q tasks/worker-port-span/tests -p feature_evidence --feature-type PortSpan --feature-evidence baseline.json`
```text
FFFFFFFFFFFFFFFFFFFFFFF                                                  [100%]
================================== FAILURES ===================================
E   AttributeError: PortSpan
<click>\src\click\__init__.py:144: AttributeError: PortSpan
E   AttributeError: PortSpan
<click>\src\click\__init__.py:144: AttributeError: PortSpan
E   AttributeError: PortSpan
<click>\src\click\__init__.py:144: AttributeError: PortSpan
E   AttributeError: PortSpan
<click>\src\click\__init__.py:144: AttributeError: PortSpan
E   AttributeError: PortSpan
<click>\src\click\__init__.py:144: AttributeError: PortSpan
E   AttributeError: PortSpan
<click>\src\click\__init__.py:144: AttributeError: PortSpan
E   AttributeError: PortSpan
<click>\src\click\__init__.py:144: AttributeError: PortSpan
E   AttributeError: PortSpan
<click>\src\click\__init__.py:144: AttributeError: PortSpan
E   AttributeError: PortSpan
<click>\src\click\__init__.py:144: AttributeError: PortSpan
E   AttributeError: PortSpan
<click>\src\click\__init__.py:144: AttributeError: PortSpan
E   AttributeError: PortSpan
<click>\src\click\__init__.py:144: AttributeError: PortSpan
E   AttributeError: PortSpan
<click>\src\click\__init__.py:144: AttributeError: PortSpan
E   AttributeError: PortSpan
<click>\src\click\__init__.py:144: AttributeError: PortSpan
E   AttributeError: PortSpan
<click>\src\click\__init__.py:144: AttributeError: PortSpan
E   AttributeError: PortSpan
<click>\src\click\__init__.py:144: AttributeError: PortSpan
E   AttributeError: PortSpan
<click>\src\click\__init__.py:144: AttributeError: PortSpan
E   AttributeError: PortSpan
<click>\src\click\__init__.py:144: AttributeError: PortSpan
E   AttributeError: PortSpan
<click>\src\click\__init__.py:144: AttributeError: PortSpan
E   AttributeError: PortSpan
<click>\src\click\__init__.py:144: AttributeError: PortSpan
E   AttributeError: PortSpan
<click>\src\click\__init__.py:144: AttributeError: PortSpan
E   AttributeError: PortSpan
<click>\src\click\__init__.py:144: AttributeError: PortSpan
E   AttributeError: PortSpan
<click>\src\click\__init__.py:144: AttributeError: PortSpan
E   AttributeError: PortSpan
<click>\src\click\__init__.py:144: AttributeError: PortSpan
=========================== short test summary info ===========================
FAILED tasks/worker-port-span/tests/test_PortSpan.py::test_port_span_valid[443-expected0]
FAILED tasks/worker-port-span/tests/test_PortSpan.py::test_port_span_valid[001..010-expected1]
FAILED tasks/worker-port-span/tests/test_PortSpan.py::test_port_span_valid[65535..65535-expected2]
FAILED tasks/worker-port-span/tests/test_PortSpan.py::test_port_span_valid[1-expected3]
FAILED tasks/worker-port-span/tests/test_PortSpan.py::test_port_span_valid[8000..8080-expected4]
FAILED tasks/worker-port-span/tests/test_PortSpan.py::test_port_span_none - A...
FAILED tasks/worker-port-span/tests/test_PortSpan.py::test_port_span_invalid[]
FAILED tasks/worker-port-span/tests/test_PortSpan.py::test_port_span_invalid[0]
FAILED tasks/worker-port-span/tests/test_PortSpan.py::test_port_span_invalid[0..10]
FAILED tasks/worker-port-span/tests/test_PortSpan.py::test_port_span_invalid[65536]
FAILED tasks/worker-port-span/tests/test_PortSpan.py::test_port_span_invalid[1..65536]
FAILED tasks/worker-port-span/tests/test_PortSpan.py::test_port_span_invalid[90..80]
FAILED tasks/worker-port-span/tests/test_PortSpan.py::test_port_span_invalid[1..]
FAILED tasks/worker-port-span/tests/test_PortSpan.py::test_port_span_invalid[..2]
FAILED tasks/worker-port-span/tests/test_PortSpan.py::test_port_span_invalid[1..2..3]
FAILED tasks/worker-port-span/tests/test_PortSpan.py::test_port_span_invalid[\uff11]
FAILED tasks/worker-port-span/tests/test_PortSpan.py::test_port_span_invalid[+2]
FAILED tasks/worker-port-span/tests/test_PortSpan.py::test_port_span_invalid[-2]
FAILED tasks/worker-port-span/tests/test_PortSpan.py::test_port_span_invalid[2 ..3]
FAILED tasks/worker-port-span/tests/test_PortSpan.py::test_port_span_invalid[ 443]
FAILED tasks/worker-port-span/tests/test_PortSpan.py::test_port_span_invalid[443 ]
FAILED tasks/worker-port-span/tests/test_PortSpan.py::test_port_span_invalid[abc]
FAILED tasks/worker-port-span/tests/test_PortSpan.py::test_port_span_cli - At...
23 failed in 0.11s
```

### 2. Post-patch Feature Tests
Command: `PYTHONPATH=<click>/src python -m pytest -p no:asyncio --tb=line -q tasks/worker-port-span/tests -p feature_evidence --feature-type PortSpan --feature-evidence patched.json`
```text
.......................                                                  [100%]
23 passed in 0.05s
```

### 3. Click Regression Suite (Post-patch)
Command: `PYTHONPATH=src python -m pytest -p no:asyncio -q`
```text
........................................................................ [  2%]
........................................................................ [  5%]
........................................................................ [  8%]
................................x....................................... [ 11%]
........................................................................ [ 14%]
........................................................................ [ 17%]
........................................................................ [ 20%]
........................................................................ [ 23%]
........................................................................ [ 26%]
........................................................................ [ 29%]
........................................................................ [ 32%]
........................................................................ [ 35%]
........................................................................ [ 38%]
........................................................................ [ 40%]
........................................................................ [ 43%]
........................................................................ [ 46%]
........................................................................ [ 49%]
........................................................................ [ 52%]
........................................................................ [ 55%]
........................................................................ [ 58%]
........................................................................ [ 61%]
.............................ss..........................ssss........... [ 64%]
.....................ssssssssssss......................ssssss........... [ 67%]
........................................................................ [ 70%]
........................................................................ [ 73%]
........ssss.ssssss................................s.................... [ 76%]
...............................sssssssssssssssssssssssssssssssssssssssss [ 79%]
sssssssssssssssssssss...........................................sssss... [ 81%]
sssss................................................................... [ 84%]
........................................................................ [ 87%]
........................................................................ [ 90%]
........................................................................ [ 93%]
........................................................................ [ 96%]
........................................................................ [ 99%]
...........                                                              [100%]
2351 passed, 107 skipped, 31000 deselected, 1 xfailed in 7.39s
```
