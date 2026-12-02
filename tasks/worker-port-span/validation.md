# Validation Report: `worker-port-span` (`click.PortSpan`)

- **Generated (UTC):** 2026-12-02T09:14:56Z
- **Click Version / Commit:** `8.5.1` (`cf19179e8e2fd54c601378cec9e0d21bb12b6fb1`)
- **Solution Patch Present:** `False`
- **Overall Status:** **BASELINE_VERIFIED_AWAITING_PATCH**

## Check Summary

| Check | Status | Exit Code | Summary |
| --- | --- | --- | --- |
| Pre-patch feature tests | `FAIL_AS_EXPECTED` | `1` | 23 failed in 0.26s |
| Post-patch feature tests | `PENDING` | `None` | Awaiting Teammate 1 solution.patch |
| Click regression suite | `PENDING` | `None` | Awaiting Teammate 1 solution.patch |

## Recorded Outputs

### 1. Pre-patch Feature Tests (Baseline)
Command: `PYTHONPATH=<click>/src python -m pytest -p no:asyncio --tb=line -q tasks/worker-port-span/tests`
```text
FFFFFFFFFFFFFFFFFFFFFFF                                                  [100%]
================================== FAILURES ===================================
C:\Users\ASUS\AppData\Local\Temp\click-val-worker-port-span-oklccxok\click\src\click\__init__.py:144: AttributeError: PortSpan
C:\Users\ASUS\AppData\Local\Temp\click-val-worker-port-span-oklccxok\click\src\click\__init__.py:144: AttributeError: PortSpan
C:\Users\ASUS\AppData\Local\Temp\click-val-worker-port-span-oklccxok\click\src\click\__init__.py:144: AttributeError: PortSpan
C:\Users\ASUS\AppData\Local\Temp\click-val-worker-port-span-oklccxok\click\src\click\__init__.py:144: AttributeError: PortSpan
C:\Users\ASUS\AppData\Local\Temp\click-val-worker-port-span-oklccxok\click\src\click\__init__.py:144: AttributeError: PortSpan
C:\Users\ASUS\AppData\Local\Temp\click-val-worker-port-span-oklccxok\click\src\click\__init__.py:144: AttributeError: PortSpan
C:\Users\ASUS\AppData\Local\Temp\click-val-worker-port-span-oklccxok\click\src\click\__init__.py:144: AttributeError: PortSpan
C:\Users\ASUS\AppData\Local\Temp\click-val-worker-port-span-oklccxok\click\src\click\__init__.py:144: AttributeError: PortSpan
C:\Users\ASUS\AppData\Local\Temp\click-val-worker-port-span-oklccxok\click\src\click\__init__.py:144: AttributeError: PortSpan
C:\Users\ASUS\AppData\Local\Temp\click-val-worker-port-span-oklccxok\click\src\click\__init__.py:144: AttributeError: PortSpan
C:\Users\ASUS\AppData\Local\Temp\click-val-worker-port-span-oklccxok\click\src\click\__init__.py:144: AttributeError: PortSpan
C:\Users\ASUS\AppData\Local\Temp\click-val-worker-port-span-oklccxok\click\src\click\__init__.py:144: AttributeError: PortSpan
C:\Users\ASUS\AppData\Local\Temp\click-val-worker-port-span-oklccxok\click\src\click\__init__.py:144: AttributeError: PortSpan
C:\Users\ASUS\AppData\Local\Temp\click-val-worker-port-span-oklccxok\click\src\click\__init__.py:144: AttributeError: PortSpan
C:\Users\ASUS\AppData\Local\Temp\click-val-worker-port-span-oklccxok\click\src\click\__init__.py:144: AttributeError: PortSpan
C:\Users\ASUS\AppData\Local\Temp\click-val-worker-port-span-oklccxok\click\src\click\__init__.py:144: AttributeError: PortSpan
C:\Users\ASUS\AppData\Local\Temp\click-val-worker-port-span-oklccxok\click\src\click\__init__.py:144: AttributeError: PortSpan
C:\Users\ASUS\AppData\Local\Temp\click-val-worker-port-span-oklccxok\click\src\click\__init__.py:144: AttributeError: PortSpan
C:\Users\ASUS\AppData\Local\Temp\click-val-worker-port-span-oklccxok\click\src\click\__init__.py:144: AttributeError: PortSpan
C:\Users\ASUS\AppData\Local\Temp\click-val-worker-port-span-oklccxok\click\src\click\__init__.py:144: AttributeError: PortSpan
C:\Users\ASUS\AppData\Local\Temp\click-val-worker-port-span-oklccxok\click\src\click\__init__.py:144: AttributeError: PortSpan
C:\Users\ASUS\AppData\Local\Temp\click-val-worker-port-span-oklccxok\click\src\click\__init__.py:144: AttributeError: PortSpan
C:\Users\ASUS\AppData\Local\Temp\click-val-worker-port-span-oklccxok\click\src\click\__init__.py:144: AttributeError: PortSpan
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
23 failed in 0.26s
```
