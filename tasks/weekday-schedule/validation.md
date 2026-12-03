# Validation Report: `weekday-schedule` (`click.WeekdaySchedule`)

- **Generated (UTC):** 2026-12-03T09:52:38Z
- **Click Version / Commit:** `8.5.1` (`cf19179e8e2fd54c601378cec9e0d21bb12b6fb1`)
- **Solution Patch Present:** `True`
- **Overall Status:** **PASSED**

## Check Summary

| Check | Status | Exit Code | Summary |
| --- | --- | --- | --- |
| Pre-patch feature tests | `FAIL_AS_EXPECTED` | `1` | 22 failed in 0.11s |
| Post-patch feature tests | `PASS` | `0` | 22 passed in 0.05s |
| Click regression suite | `PASS` | `0` | 2351 passed, 107 skipped, 31000 deselected, 1 xfailed in 8.34s |

## Recorded Outputs

### 1. Pre-patch Feature Tests (Baseline)
Command: `PYTHONPATH=<click>/src python -m pytest -p no:asyncio --tb=line -q tasks/weekday-schedule/tests -p feature_evidence --feature-type WeekdaySchedule --feature-evidence baseline.json`
```text
FFFFFFFFFFFFFFFFFFFFFF                                                   [100%]
================================== FAILURES ===================================
E   AttributeError: WeekdaySchedule
<click>\src\click\__init__.py:144: AttributeError: WeekdaySchedule
E   AttributeError: WeekdaySchedule
<click>\src\click\__init__.py:144: AttributeError: WeekdaySchedule
E   AttributeError: WeekdaySchedule
<click>\src\click\__init__.py:144: AttributeError: WeekdaySchedule
E   AttributeError: WeekdaySchedule
<click>\src\click\__init__.py:144: AttributeError: WeekdaySchedule
E   AttributeError: WeekdaySchedule
<click>\src\click\__init__.py:144: AttributeError: WeekdaySchedule
E   AttributeError: WeekdaySchedule
<click>\src\click\__init__.py:144: AttributeError: WeekdaySchedule
E   AttributeError: WeekdaySchedule
<click>\src\click\__init__.py:144: AttributeError: WeekdaySchedule
E   AttributeError: WeekdaySchedule
<click>\src\click\__init__.py:144: AttributeError: WeekdaySchedule
E   AttributeError: WeekdaySchedule
<click>\src\click\__init__.py:144: AttributeError: WeekdaySchedule
E   AttributeError: WeekdaySchedule
<click>\src\click\__init__.py:144: AttributeError: WeekdaySchedule
E   AttributeError: WeekdaySchedule
<click>\src\click\__init__.py:144: AttributeError: WeekdaySchedule
E   AttributeError: WeekdaySchedule
<click>\src\click\__init__.py:144: AttributeError: WeekdaySchedule
E   AttributeError: WeekdaySchedule
<click>\src\click\__init__.py:144: AttributeError: WeekdaySchedule
E   AttributeError: WeekdaySchedule
<click>\src\click\__init__.py:144: AttributeError: WeekdaySchedule
E   AttributeError: WeekdaySchedule
<click>\src\click\__init__.py:144: AttributeError: WeekdaySchedule
E   AttributeError: WeekdaySchedule
<click>\src\click\__init__.py:144: AttributeError: WeekdaySchedule
E   AttributeError: WeekdaySchedule
<click>\src\click\__init__.py:144: AttributeError: WeekdaySchedule
E   AttributeError: WeekdaySchedule
<click>\src\click\__init__.py:144: AttributeError: WeekdaySchedule
E   AttributeError: WeekdaySchedule
<click>\src\click\__init__.py:144: AttributeError: WeekdaySchedule
E   AttributeError: WeekdaySchedule
<click>\src\click\__init__.py:144: AttributeError: WeekdaySchedule
E   AttributeError: WeekdaySchedule
<click>\src\click\__init__.py:144: AttributeError: WeekdaySchedule
E   AttributeError: WeekdaySchedule
<click>\src\click\__init__.py:144: AttributeError: WeekdaySchedule
=========================== short test summary info ===========================
FAILED tasks/weekday-schedule/tests/test_WeekdaySchedule.py::test_weekday_schedule_valid[fri-mon-expected0]
FAILED tasks/weekday-schedule/tests/test_WeekdaySchedule.py::test_weekday_schedule_valid[mon-mon-expected1]
FAILED tasks/weekday-schedule/tests/test_WeekdaySchedule.py::test_weekday_schedule_valid[wed,mon-wed-expected2]
FAILED tasks/weekday-schedule/tests/test_WeekdaySchedule.py::test_weekday_schedule_valid[sun-expected3]
FAILED tasks/weekday-schedule/tests/test_WeekdaySchedule.py::test_weekday_schedule_valid[mon,tue,mon-expected4]
FAILED tasks/weekday-schedule/tests/test_WeekdaySchedule.py::test_weekday_schedule_valid[mon-sun-expected5]
FAILED tasks/weekday-schedule/tests/test_WeekdaySchedule.py::test_weekday_schedule_valid[sat-sun,fri-expected6]
FAILED tasks/weekday-schedule/tests/test_WeekdaySchedule.py::test_weekday_schedule_none
FAILED tasks/weekday-schedule/tests/test_WeekdaySchedule.py::test_weekday_schedule_invalid[]
FAILED tasks/weekday-schedule/tests/test_WeekdaySchedule.py::test_weekday_schedule_invalid[Sun]
FAILED tasks/weekday-schedule/tests/test_WeekdaySchedule.py::test_weekday_schedule_invalid[MON]
FAILED tasks/weekday-schedule/tests/test_WeekdaySchedule.py::test_weekday_schedule_invalid[mon,]
FAILED tasks/weekday-schedule/tests/test_WeekdaySchedule.py::test_weekday_schedule_invalid[,mon]
FAILED tasks/weekday-schedule/tests/test_WeekdaySchedule.py::test_weekday_schedule_invalid[mon,,tue]
FAILED tasks/weekday-schedule/tests/test_WeekdaySchedule.py::test_weekday_schedule_invalid[sat--sun]
FAILED tasks/weekday-schedule/tests/test_WeekdaySchedule.py::test_weekday_schedule_invalid[mon-tue-wed]
FAILED tasks/weekday-schedule/tests/test_WeekdaySchedule.py::test_weekday_schedule_invalid[mon, fri]
FAILED tasks/weekday-schedule/tests/test_WeekdaySchedule.py::test_weekday_schedule_invalid[ mon]
FAILED tasks/weekday-schedule/tests/test_WeekdaySchedule.py::test_weekday_schedule_invalid[mon ]
FAILED tasks/weekday-schedule/tests/test_WeekdaySchedule.py::test_weekday_schedule_invalid[xxx]
FAILED tasks/weekday-schedule/tests/test_WeekdaySchedule.py::test_weekday_schedule_invalid[mon-xxx]
FAILED tasks/weekday-schedule/tests/test_WeekdaySchedule.py::test_weekday_schedule_cli
22 failed in 0.11s
```

### 2. Post-patch Feature Tests
Command: `PYTHONPATH=<click>/src python -m pytest -p no:asyncio --tb=line -q tasks/weekday-schedule/tests -p feature_evidence --feature-type WeekdaySchedule --feature-evidence patched.json`
```text
......................                                                   [100%]
22 passed in 0.05s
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
2351 passed, 107 skipped, 31000 deselected, 1 xfailed in 8.34s
```
