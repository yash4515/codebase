# Coding Task Factory — Teammate 2 Validation Summary

- **Generated (UTC):** 2026-12-03T09:52:38Z
- **Click Baseline:** `8.5.1` at `cf19179e8e2fd54c601378cec9e0d21bb12b6fb1`

| Task | Type | Patch | Pre-patch | Post-patch | Regression | Overall |
| --- | --- | --- | --- | --- | --- | --- |
| `retry-delay` | `click.DurationSeconds` | `tasks/retry-delay/solution.patch` | `FAIL_AS_EXPECTED` (42 failed in 0.21s) | `PASS` (42 passed in 0.14s) | `PASS` (2400 passed, 107 skipped, 31000 deselected, 1 xfailed in 8.28s) | **PASSED** |
| `weekday-schedule` | `click.WeekdaySchedule` | `tasks/weekday-schedule/solution.patch` | `FAIL_AS_EXPECTED` (22 failed in 0.11s) | `PASS` (22 passed in 0.05s) | `PASS` (2351 passed, 107 skipped, 31000 deselected, 1 xfailed in 8.34s) | **PASSED** |
| `deployment-labels` | `click.LabelMap` | `tasks/deployment-labels/solution.patch` | `FAIL_AS_EXPECTED` (17 failed in 0.10s) | `PASS` (17 passed in 0.05s) | `PASS` (2351 passed, 107 skipped, 31000 deselected, 1 xfailed in 7.63s) | **PASSED** |
| `worker-port-span` | `click.PortSpan` | `tasks/worker-port-span/solution.patch` | `FAIL_AS_EXPECTED` (23 failed in 0.11s) | `PASS` (23 passed in 0.05s) | `PASS` (2351 passed, 107 skipped, 31000 deselected, 1 xfailed in 7.39s) | **PASSED** |
| `report-columns` | `click.ColumnProjection` | `tasks/report-columns/solution.patch` | `FAIL_AS_EXPECTED` (21 failed in 0.10s) | `PASS` (21 passed in 0.08s) | `PASS` (2351 passed, 107 skipped, 31000 deselected, 1 xfailed in 8.55s) | **PASSED** |

## Reproduction & Harbor Commands

- **Validate all tasks:** `python validate.py`
- **Validate one task:** `python validate.py --task <slug>`
- **Run feature tests directly (Harbor container):** `python -m pytest -p no:asyncio -q tasks/<slug>/tests`
