# Coding Task Factory — Teammate 2 Validation Summary

- **Generated (UTC):** 2026-12-02T09:48:28Z
- **Click Baseline:** `8.5.1` at `cf19179e8e2fd54c601378cec9e0d21bb12b6fb1`

| Task | Type | Patch | Pre-patch | Post-patch | Regression | Overall |
| --- | --- | --- | --- | --- | --- | --- |
| `retry-delay` | `click.DurationSeconds` | `tasks/retry-delay/solution.patch` | `FAIL_AS_EXPECTED` (42 failed in 0.41s) | `PASS` (42 passed in 0.16s) | `PASS` (2400 passed, 107 skipped, 31000 deselected, 1 xfailed in 15.99s) | **PASSED** |
| `weekday-schedule` | `click.WeekdaySchedule` | _missing_ | `FAIL_AS_EXPECTED` (22 failed in 0.25s) | `PENDING` | `PENDING` | **BASELINE_VERIFIED_AWAITING_PATCH** |
| `deployment-labels` | `click.LabelMap` | _missing_ | `FAIL_AS_EXPECTED` (17 failed in 0.20s) | `PENDING` | `PENDING` | **BASELINE_VERIFIED_AWAITING_PATCH** |
| `worker-port-span` | `click.PortSpan` | _missing_ | `FAIL_AS_EXPECTED` (23 failed in 0.24s) | `PENDING` | `PENDING` | **BASELINE_VERIFIED_AWAITING_PATCH** |
| `report-columns` | `click.ColumnProjection` | _missing_ | `FAIL_AS_EXPECTED` (21 failed in 0.23s) | `PENDING` | `PENDING` | **BASELINE_VERIFIED_AWAITING_PATCH** |

## Reproduction & Harbor Commands

- **Validate all tasks:** `python validate.py`
- **Validate one task:** `python validate.py --task <slug>`
- **Run feature tests directly (Harbor container):** `python -m pytest -p no:asyncio -q tasks/<slug>/tests`
