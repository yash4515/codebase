# Validation Report: `report-columns` (`click.ColumnProjection`)

- **Generated (UTC):** 2026-12-03T09:52:38Z
- **Click Version / Commit:** `8.5.1` (`cf19179e8e2fd54c601378cec9e0d21bb12b6fb1`)
- **Solution Patch Present:** `True`
- **Overall Status:** **PASSED**

## Check Summary

| Check | Status | Exit Code | Summary |
| --- | --- | --- | --- |
| Pre-patch feature tests | `FAIL_AS_EXPECTED` | `1` | 21 failed in 0.10s |
| Post-patch feature tests | `PASS` | `0` | 21 passed in 0.08s |
| Click regression suite | `PASS` | `0` | 2351 passed, 107 skipped, 31000 deselected, 1 xfailed in 8.55s |

## Recorded Outputs

### 1. Pre-patch Feature Tests (Baseline)
Command: `PYTHONPATH=<click>/src python -m pytest -p no:asyncio --tb=line -q tasks/report-columns/tests -p feature_evidence --feature-type ColumnProjection --feature-evidence baseline.json`
```text
FFFFFFFFFFFFFFFFFFFFF                                                    [100%]
================================== FAILURES ===================================
E   AttributeError: ColumnProjection
<click>\src\click\__init__.py:144: AttributeError: ColumnProjection
E   AttributeError: ColumnProjection
<click>\src\click\__init__.py:144: AttributeError: ColumnProjection
E   AttributeError: ColumnProjection
<click>\src\click\__init__.py:144: AttributeError: ColumnProjection
E   AttributeError: ColumnProjection
<click>\src\click\__init__.py:144: AttributeError: ColumnProjection
E   AttributeError: ColumnProjection
<click>\src\click\__init__.py:144: AttributeError: ColumnProjection
E   AttributeError: ColumnProjection
<click>\src\click\__init__.py:144: AttributeError: ColumnProjection
E   AttributeError: ColumnProjection
<click>\src\click\__init__.py:144: AttributeError: ColumnProjection
E   AttributeError: ColumnProjection
<click>\src\click\__init__.py:144: AttributeError: ColumnProjection
E   AttributeError: ColumnProjection
<click>\src\click\__init__.py:144: AttributeError: ColumnProjection
E   AttributeError: ColumnProjection
<click>\src\click\__init__.py:144: AttributeError: ColumnProjection
E   AttributeError: ColumnProjection
<click>\src\click\__init__.py:144: AttributeError: ColumnProjection
E   AttributeError: ColumnProjection
<click>\src\click\__init__.py:144: AttributeError: ColumnProjection
E   AttributeError: ColumnProjection
<click>\src\click\__init__.py:144: AttributeError: ColumnProjection
E   AttributeError: ColumnProjection
<click>\src\click\__init__.py:144: AttributeError: ColumnProjection
E   AttributeError: ColumnProjection
<click>\src\click\__init__.py:144: AttributeError: ColumnProjection
E   AttributeError: ColumnProjection
<click>\src\click\__init__.py:144: AttributeError: ColumnProjection
E   AttributeError: ColumnProjection
<click>\src\click\__init__.py:144: AttributeError: ColumnProjection
E   AttributeError: ColumnProjection
<click>\src\click\__init__.py:144: AttributeError: ColumnProjection
E   AttributeError: ColumnProjection
<click>\src\click\__init__.py:144: AttributeError: ColumnProjection
E   AttributeError: ColumnProjection
<click>\src\click\__init__.py:144: AttributeError: ColumnProjection
E   AttributeError: ColumnProjection
<click>\src\click\__init__.py:144: AttributeError: ColumnProjection
=========================== short test summary info ===========================
FAILED tasks/report-columns/tests/test_ColumnProjection.py::test_column_projection_valid[id,name,-id,id-expected0]
FAILED tasks/report-columns/tests/test_ColumnProjection.py::test_column_projection_valid[id,id-expected1]
FAILED tasks/report-columns/tests/test_ColumnProjection.py::test_column_projection_valid[-x-expected2]
FAILED tasks/report-columns/tests/test_ColumnProjection.py::test_column_projection_valid[a1,-a1-expected3]
FAILED tasks/report-columns/tests/test_ColumnProjection.py::test_column_projection_valid[-x,first_col-expected4]
FAILED tasks/report-columns/tests/test_ColumnProjection.py::test_column_projection_valid[a,b,c,-b-expected5]
FAILED tasks/report-columns/tests/test_ColumnProjection.py::test_column_projection_none
FAILED tasks/report-columns/tests/test_ColumnProjection.py::test_column_projection_invalid[]
FAILED tasks/report-columns/tests/test_ColumnProjection.py::test_column_projection_invalid[a,]
FAILED tasks/report-columns/tests/test_ColumnProjection.py::test_column_projection_invalid[,a]
FAILED tasks/report-columns/tests/test_ColumnProjection.py::test_column_projection_invalid[a,,b]
FAILED tasks/report-columns/tests/test_ColumnProjection.py::test_column_projection_invalid[A]
FAILED tasks/report-columns/tests/test_ColumnProjection.py::test_column_projection_invalid[-]
FAILED tasks/report-columns/tests/test_ColumnProjection.py::test_column_projection_invalid[a, b]
FAILED tasks/report-columns/tests/test_ColumnProjection.py::test_column_projection_invalid[ a]
FAILED tasks/report-columns/tests/test_ColumnProjection.py::test_column_projection_invalid[a ]
FAILED tasks/report-columns/tests/test_ColumnProjection.py::test_column_projection_invalid[0x]
FAILED tasks/report-columns/tests/test_ColumnProjection.py::test_column_projection_invalid[--x]
FAILED tasks/report-columns/tests/test_ColumnProjection.py::test_column_projection_invalid[-A]
FAILED tasks/report-columns/tests/test_ColumnProjection.py::test_column_projection_invalid[_col]
FAILED tasks/report-columns/tests/test_ColumnProjection.py::test_column_projection_cli
21 failed in 0.10s
```

### 2. Post-patch Feature Tests
Command: `PYTHONPATH=<click>/src python -m pytest -p no:asyncio --tb=line -q tasks/report-columns/tests -p feature_evidence --feature-type ColumnProjection --feature-evidence patched.json`
```text
.....................                                                    [100%]
21 passed in 0.08s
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
2351 passed, 107 skipped, 31000 deselected, 1 xfailed in 8.55s
```
