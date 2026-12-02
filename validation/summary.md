# Coding Task Factory — Teammate 2 Validation Summary

- **Generated (UTC):** 2026-12-02T09:14:56Z
- **Click Baseline:** `8.5.1` at `cf19179e8e2fd54c601378cec9e0d21bb12b6fb1`

| Task | Type | Patch | Pre-patch | Post-patch | Regression | Overall |
| --- | --- | --- | --- | --- | --- | --- |
| `retry-delay` | `click.DurationSeconds` | `tasks/retry-delay/solution.patch` | `FAIL_AS_EXPECTED` (40 failed in 0.46s) | `PASS` (40 passed in 0.09s) | `PASS` (2399 passed, 108 skipped, 31000 deselected, 1 xfailed in 10.37s) | **PASSED** |
| `weekday-schedule` | `click.WeekdaySchedule` | _missing_ | `FAIL_AS_EXPECTED` (22 failed in 0.27s) | `PENDING` | `PENDING` | **BASELINE_VERIFIED_AWAITING_PATCH** |
| `deployment-labels` | `click.LabelMap` | _missing_ | `FAIL_AS_EXPECTED` (17 failed in 0.21s) | `PENDING` | `PENDING` | **BASELINE_VERIFIED_AWAITING_PATCH** |
| `worker-port-span` | `click.PortSpan` | _missing_ | `FAIL_AS_EXPECTED` (23 failed in 0.26s) | `PENDING` | `PENDING` | **BASELINE_VERIFIED_AWAITING_PATCH** |
| `report-columns` | `click.ColumnProjection` | _missing_ | `FAIL_AS_EXPECTED` (21 failed in 0.27s) | `PENDING` | `PENDING` | **BASELINE_VERIFIED_AWAITING_PATCH** |

## Reproduction & Harbor Commands

- **Validate all tasks:** `python validate.py`
- **Validate one task:** `python validate.py --task <slug>`
- **Run feature tests directly (Harbor container):** `python -m pytest -p no:asyncio -q tasks/<slug>/tests`
