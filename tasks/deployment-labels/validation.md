# Validation Report: `deployment-labels` (`click.LabelMap`)

- **Generated (UTC):** 2026-12-03T09:52:38Z
- **Click Version / Commit:** `8.5.1` (`cf19179e8e2fd54c601378cec9e0d21bb12b6fb1`)
- **Solution Patch Present:** `True`
- **Overall Status:** **PASSED**

## Check Summary

| Check | Status | Exit Code | Summary |
| --- | --- | --- | --- |
| Pre-patch feature tests | `FAIL_AS_EXPECTED` | `1` | 17 failed in 0.10s |
| Post-patch feature tests | `PASS` | `0` | 17 passed in 0.05s |
| Click regression suite | `PASS` | `0` | 2351 passed, 107 skipped, 31000 deselected, 1 xfailed in 7.63s |

## Recorded Outputs

### 1. Pre-patch Feature Tests (Baseline)
Command: `PYTHONPATH=<click>/src python -m pytest -p no:asyncio --tb=line -q tasks/deployment-labels/tests -p feature_evidence --feature-type LabelMap --feature-evidence baseline.json`
```text
FFFFFFFFFFFFFFFFF                                                        [100%]
================================== FAILURES ===================================
E   AttributeError: LabelMap
<click>\src\click\__init__.py:144: AttributeError: LabelMap
E   AttributeError: LabelMap
<click>\src\click\__init__.py:144: AttributeError: LabelMap
E   AttributeError: LabelMap
<click>\src\click\__init__.py:144: AttributeError: LabelMap
E   AttributeError: LabelMap
<click>\src\click\__init__.py:144: AttributeError: LabelMap
E   AttributeError: LabelMap
<click>\src\click\__init__.py:144: AttributeError: LabelMap
E   AttributeError: LabelMap
<click>\src\click\__init__.py:144: AttributeError: LabelMap
E   AttributeError: LabelMap
<click>\src\click\__init__.py:144: AttributeError: LabelMap
E   AttributeError: LabelMap
<click>\src\click\__init__.py:144: AttributeError: LabelMap
E   AttributeError: LabelMap
<click>\src\click\__init__.py:144: AttributeError: LabelMap
E   AttributeError: LabelMap
<click>\src\click\__init__.py:144: AttributeError: LabelMap
E   AttributeError: LabelMap
<click>\src\click\__init__.py:144: AttributeError: LabelMap
E   AttributeError: LabelMap
<click>\src\click\__init__.py:144: AttributeError: LabelMap
E   AttributeError: LabelMap
<click>\src\click\__init__.py:144: AttributeError: LabelMap
E   AttributeError: LabelMap
<click>\src\click\__init__.py:144: AttributeError: LabelMap
E   AttributeError: LabelMap
<click>\src\click\__init__.py:144: AttributeError: LabelMap
E   AttributeError: LabelMap
<click>\src\click\__init__.py:144: AttributeError: LabelMap
E   AttributeError: LabelMap
<click>\src\click\__init__.py:144: AttributeError: LabelMap
=========================== short test summary info ===========================
FAILED tasks/deployment-labels/tests/test_LabelMap.py::test_label_map_valid[env=prod-expected0]
FAILED tasks/deployment-labels/tests/test_LabelMap.py::test_label_map_valid[ A = 1 , a=x=y-expected1]
FAILED tasks/deployment-labels/tests/test_LabelMap.py::test_label_map_valid[_x2=hello world-expected2]
FAILED tasks/deployment-labels/tests/test_LabelMap.py::test_label_map_valid[tier=web,region=us-east-1-expected3]
FAILED tasks/deployment-labels/tests/test_LabelMap.py::test_label_map_none - ...
FAILED tasks/deployment-labels/tests/test_LabelMap.py::test_label_map_invalid[]
FAILED tasks/deployment-labels/tests/test_LabelMap.py::test_label_map_invalid[env]
FAILED tasks/deployment-labels/tests/test_LabelMap.py::test_label_map_invalid[a=1, a =2]
FAILED tasks/deployment-labels/tests/test_LabelMap.py::test_label_map_invalid[a= ]
FAILED tasks/deployment-labels/tests/test_LabelMap.py::test_label_map_invalid[a=]
FAILED tasks/deployment-labels/tests/test_LabelMap.py::test_label_map_invalid[=val]
FAILED tasks/deployment-labels/tests/test_LabelMap.py::test_label_map_invalid[7k=z]
FAILED tasks/deployment-labels/tests/test_LabelMap.py::test_label_map_invalid[a=x,]
FAILED tasks/deployment-labels/tests/test_LabelMap.py::test_label_map_invalid[,a=x]
FAILED tasks/deployment-labels/tests/test_LabelMap.py::test_label_map_invalid[\xf1=x]
FAILED tasks/deployment-labels/tests/test_LabelMap.py::test_label_map_invalid[a-b=1]
FAILED tasks/deployment-labels/tests/test_LabelMap.py::test_label_map_cli - A...
17 failed in 0.10s
```

### 2. Post-patch Feature Tests
Command: `PYTHONPATH=<click>/src python -m pytest -p no:asyncio --tb=line -q tasks/deployment-labels/tests -p feature_evidence --feature-type LabelMap --feature-evidence patched.json`
```text
.................                                                        [100%]
17 passed in 0.05s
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
2351 passed, 107 skipped, 31000 deselected, 1 xfailed in 7.63s
```
