# Validation Report: `worker-port-span` (`click.PortSpan`)

- **Generated (UTC):** 2026-12-02T08:46:45Z
- **Click Version / Commit:** `8.5.1` (`cf19179e8e2fd54c601378cec9e0d21bb12b6fb1`)
- **Solution Patch Present:** `False`
- **Overall Status:** **BASELINE_VERIFIED_AWAITING_PATCH**

## Check Summary

| Check | Status | Exit Code | Summary |
| --- | --- | --- | --- |
| Pre-patch feature tests | `FAIL_AS_EXPECTED` | `1` | 23 failed in 0.79s |
| Post-patch feature tests | `PENDING` | `None` | Awaiting Teammate 1 solution.patch |
| Click regression suite | `PENDING` | `None` | Awaiting Teammate 1 solution.patch |

## Recorded Outputs

### 1. Pre-patch Feature Tests (Baseline)
Command: `PYTHONPATH=<click>/src python -m pytest -p no:asyncio -q tasks/worker-port-span/tests`
```text
FFFFFFFFFFFFFFFFFFFFFFF                                                  [100%]
================================== FAILURES ===================================
_____________________ test_port_span_valid[443-expected0] _____________________

raw = '443', expected = (443, 443)

    @pytest.mark.parametrize(
        ("raw", "expected"),
        [
            ("443", (443, 443)),
            ("001..010", (1, 10)),
            ("65535..65535", (65535, 65535)),
            ("1", (1, 1)),
            ("8000..8080", (8000, 8080)),
        ],
    )
    def test_port_span_valid(raw, expected):
>       param_type = click.PortSpan()

tasks\worker-port-span\tests\test_PortSpan.py:23: 
_ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _

name = 'PortSpan'

    def __getattr__(name: str) -> object:
        import warnings
    
        if name == "BaseCommand":
            from .core import _BaseCommand
    
            warnings.warn(
                "'BaseCommand' is deprecated and will be removed in Click 9.0. Use"
                " 'Command' instead.",
                DeprecationWarning,
                stacklevel=2,
            )
            return _BaseCommand
    
        if name == "MultiCommand":
            from .core import _MultiCommand
    
            warnings.warn(
                "'MultiCommand' is deprecated and will be removed in Click 9.0. Use"
                " 'Group' instead.",
                DeprecationWarning,
                stacklevel=2,
            )
            return _MultiCommand
    
        if name == "OptionParser":
            from .parser import _OptionParser
    
            warnings.warn(
                "'OptionParser' is deprecated and will be removed in Click 9.0. The"
                " old parser is available in 'optparse'.",
                DeprecationWarning,
                stacklevel=2,
            )
            return _OptionParser
    
        if name == "__version__":
            import importlib.metadata
    
            warnings.warn(
                "The '__version__' attribute is deprecated and will be removed in"
                " Click 9.1. Use feature detection or"
                " 'importlib.metadata.version(\"click\")' instead.",
                DeprecationWarning,
                stacklevel=2,
            )
            return importlib.metadata.version("click")
    
        if name == "get_binary_stream":
            from .utils import _get_binary_stream
    
            warnings.warn(
                "'get_binary_stream' is deprecated and will be removed in Click 9.0.",
                DeprecationWarning,
                stacklevel=2,
            )
            return _get_binary_stream
    
        if name == "get_text_stream":
            from .utils import _get_text_stream
    
            warnings.warn(
                "'get_text_stream' is deprecated and will be removed in Click 9.0.",
                DeprecationWarning,
                stacklevel=2,
            )
            return _get_text_stream
    
>       raise AttributeError(name)
E       AttributeError: PortSpan

..\..\AppData\Local\Temp\click-val-worker-port-span-gj1zpux0\click\src\click\__init__.py:144: AttributeError
__________________ test_port_span_valid[001..010-expected1] ___________________

raw = '001..010', expected = (1, 10)

    @pytest.mark.parametrize(
        ("raw", "expected"),
        [
            ("443", (443, 443)),
            ("001..010", (1, 10)),
            ("65535..65535", (65535, 65535)),
            ("1", (1, 1)),
            ("8000..8080", (8000, 8080)),
        ],
    )
    def test_port_span_valid(raw, expected):
>       param_type = click.PortSpan()

tasks\worker-port-span\tests\test_PortSpan.py:23: 
_ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _

name = 'PortSpan'

    def __getattr__(name: str) -> object:
        import warnings
    
        if name == "BaseCommand":
            from .core import _BaseCommand
    
            warnings.warn(
                "'BaseCommand' is deprecated and will be removed in Click 9.0. Use"
                " 'Command' instead.",
                DeprecationWarning,
                stacklevel=2,
            )
            return _BaseCommand
    
        if name == "MultiCommand":
            from .core import _MultiCommand
    
            warnings.warn(
                "'MultiCommand' is deprecated and will be removed in Click 9.0. Use"
                " 'Group' instead.",
                DeprecationWarning,
                stacklevel=2,
            )
            return _MultiCommand
    
        if name == "OptionParser":
            from .parser import _OptionParser
    
            warnings.warn(
                "'OptionParser' is deprecated and will be removed in Click 9.0. The"
                " old parser is available in 'optparse'.",
                DeprecationWarning,
                stacklevel=2,
            )
            return _OptionParser
    
        if name == "__version__":
            import importlib.metadata
    
            warnings.warn(
                "The '__version__' attribute is deprecated and will be removed in"
                " Click 9.1. Use feature detection or"
                " 'importlib.metadata.version(\"click\")' instead.",
                DeprecationWarning,
                stacklevel=2,
            )
            return importlib.metadata.version("click")
    
        if name == "get_binary_stream":
            from .utils import _get_binary_stream
    
            warnings.warn(
                "'get_binary_stream' is deprecated and will be removed in Click 9.0.",
                DeprecationWarning,
                stacklevel=2,
            )
            return _get_binary_stream
    
        if name == "get_text_stream":
            from .utils import _get_text_stream
    
            warnings.warn(
                "'get_text_stream' is deprecated and will be removed in Click 9.0.",
                DeprecationWarning,
                stacklevel=2,
            )
            return _get_text_stream
    
>       raise AttributeError(name)
E       AttributeError: PortSpan

..\..\AppData\Local\Temp\click-val-worker-port-span-gj1zpux0\click\src\click\__init__.py:144: AttributeError
________________ test_port_span_valid[65535..65535-expected2] _________________

raw = '65535..65535', expected = (65535, 65535)

    @pytest.mark.parametrize(
        ("raw", "expected"),
        [
            ("443", (443, 443)),
            ("001..010", (1, 10)),
            ("65535..65535", (65535, 65535)),
            ("1", (1, 1)),
            ("8000..8080", (8000, 8080)),
        ],
    )
    def test_port_span_valid(raw, expected):
>       param_type = click.PortSpan()

tasks\worker-port-span\tests\test_PortSpan.py:23: 
_ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _

name = 'PortSpan'

    def __getattr__(name: str) -> object:
        import warnings
    
        if name == "BaseCommand":
            from .core import _BaseCommand
    
            warnings.warn(
                "'BaseCommand' is deprecated and will be removed in Click 9.0. Use"
                " 'Command' instead.",
                DeprecationWarning,
                stacklevel=2,
            )
            return _BaseCommand
    
        if name == "MultiCommand":
            from .core import _MultiCommand
    
            warnings.warn(
                "'MultiCommand' is deprecated and will be removed in Click 9.0. Use"
                " 'Group' instead.",
                DeprecationWarning,
                stacklevel=2,
            )
            return _MultiCommand
    
        if name == "OptionParser":
            from .parser import _OptionParser
    
            warnings.warn(
                "'OptionParser' is deprecated and will be removed in Click 9.0. The"
                " old parser is available in 'optparse'.",
                DeprecationWarning,
                stacklevel=2,
            )
            return _OptionParser
    
        if name == "__version__":
            import importlib.metadata
    
            warnings.warn(
                "The '__version__' attribute is deprecated and will be removed in"
                " Click 9.1. Use feature detection or"
                " 'importlib.metadata.version(\"click\")' instead.",
                DeprecationWarning,
                stacklevel=2,
            )
            return importlib.metadata.version("click")
    
        if name == "get_binary_stream":
            from .utils import _get_binary_stream
    
            warnings.warn(
                "'get_binary_stream' is deprecated and will be removed in Click 9.0.",
                DeprecationWarning,
                stacklevel=2,
            )
            return _get_binary_stream
    
        if name == "get_text_stream":
            from .utils import _get_text_stream
    
            warnings.warn(
                "'get_text_stream' is deprecated and will be removed in Click 9.0.",
                DeprecationWarning,
                stacklevel=2,
            )
            return _get_text_stream
    
>       raise AttributeError(name)
E       AttributeError: PortSpan

..\..\AppData\Local\Temp\click-val-worker-port-span-gj1zpux0\click\src\click\__init__.py:144: AttributeError
______________________ test_port_span_valid[1-expected3] ______________________

raw = '1', expected = (1, 1)

    @pytest.mark.parametrize(
        ("raw", "expected"),
        [
            ("443", (443, 443)),
            ("001..010", (1, 10)),
            ("65535..65535", (65535, 65535)),
            ("1", (1, 1)),
            ("8000..8080", (8000, 8080)),
        ],
    )
    def test_port_span_valid(raw, expected):
>       param_type = click.PortSpan()

tasks\worker-port-span\tests\test_PortSpan.py:23: 
_ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _

name = 'PortSpan'

    def __getattr__(name: str) -> object:
        import warnings
    
        if name == "BaseCommand":
            from .core import _BaseCommand
    
            warnings.warn(
                "'BaseCommand' is deprecated and will be removed in Click 9.0. Use"
                " 'Command' instead.",
                DeprecationWarning,
                stacklevel=2,
            )
            return _BaseCommand
    
        if name == "MultiCommand":
            from .core import _MultiCommand
    
            warnings.warn(
                "'MultiCommand' is deprecated and will be removed in Click 9.0. Use"
                " 'Group' instead.",
                DeprecationWarning,
                stacklevel=2,
            )
            return _MultiCommand
    
        if name == "OptionParser":
            from .parser import _OptionParser
    
            warnings.warn(
                "'OptionParser' is deprecated and will be removed in Click 9.0. The"
                " old parser is available in 'optparse'.",
                DeprecationWarning,
                stacklevel=2,
            )
            return _OptionParser
    
        if name == "__version__":
            import importlib.metadata
    
            warnings.warn(
                "The '__version__' attribute is deprecated and will be removed in"
                " Click 9.1. Use feature detection or"
                " 'importlib.metadata.version(\"click\")' instead.",
                DeprecationWarning,
                stacklevel=2,
            )
            return importlib.metadata.version("click")
    
        if name == "get_binary_stream":
            from .utils import _get_binary_stream
    
            warnings.warn(
                "'get_binary_stream' is deprecated and will be removed in Click 9.0.",
                DeprecationWarning,
                stacklevel=2,
            )
            return _get_binary_stream
    
        if name == "get_text_stream":
            from .utils import _get_text_stream
    
            warnings.warn(
                "'get_text_stream' is deprecated and will be removed in Click 9.0.",
                DeprecationWarning,
                stacklevel=2,
            )
            return _get_text_stream
    
>       raise AttributeError(name)
E       AttributeError: PortSpan

..\..\AppData\Local\Temp\click-val-worker-port-span-gj1zpux0\click\src\click\__init__.py:144: AttributeError
_________________ test_port_span_valid[8000..8080-expected4] __________________

raw = '8000..8080', expected = (8000, 8080)

    @pytest.mark.parametrize(
        ("raw", "expected"),
        [
            ("443", (443, 443)),
            ("001..010", (1, 10)),
            ("65535..65535", (65535, 65535)),
            ("1", (1, 1)),
            ("8000..8080", (8000, 8080)),
        ],
    )
    def test_port_span_valid(raw, expected):
>       param_type = click.PortSpan()

tasks\worker-port-span\tests\test_PortSpan.py:23: 
_ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _

name = 'PortSpan'

    def __getattr__(name: str) -> object:
        import warnings
    
        if name == "BaseCommand":
            from .core import _BaseCommand
    
            warnings.warn(
                "'BaseCommand' is deprecated and will be removed in Click 9.0. Use"
                " 'Command' instead.",
                DeprecationWarning,
                stacklevel=2,
            )
            return _BaseCommand
    
        if name == "MultiCommand":
            from .core import _MultiCommand
    
            warnings.warn(
                "'MultiCommand' is deprecated and will be removed in Click 9.0. Use"
                " 'Group' instead.",
                DeprecationWarning,
                stacklevel=2,
            )
            return _MultiCommand
    
        if name == "OptionParser":
            from .parser import _OptionParser
    
            warnings.warn(
                "'OptionParser' is deprecated and will be removed in Click 9.0. The"
                " old parser is available in 'optparse'.",
                DeprecationWarning,
                stacklevel=2,
            )
            return _OptionParser
    
        if name == "__version__":
            import importlib.metadata
    
            warnings.warn(
                "The '__version__' attribute is deprecated and will be removed in"
                " Click 9.1. Use feature detection or"
                " 'importlib.metadata.version(\"click\")' instead.",
                DeprecationWarning,
                stacklevel=2,
            )
            return importlib.metadata.version("click")
    
        if name == "get_binary_stream":
            from .utils import _get_binary_stream
    
            warnings.warn(
                "'get_binary_stream' is deprecated and will be removed in Click 9.0.",
                DeprecationWarning,
                stacklevel=2,
            )
            return _get_binary_stream
    
        if name == "get_text_stream":
            from .utils import _get_text_stream
    
            warnings.warn(
                "'get_text_stream' is deprecated and will be removed in Click 9.0.",
                DeprecationWarning,
                stacklevel=2,
            )
            return _get_text_stream
    
>       raise AttributeError(name)
E       AttributeError: PortSpan

..\..\AppData\Local\Temp\click-val-worker-port-span-gj1zpux0\click\src\click\__init__.py:144: AttributeError
_____________________________ test_port_span_none _____________________________

    def test_port_span_none():
>       param_type = click.PortSpan()

tasks\worker-port-span\tests\test_PortSpan.py:35: 
_ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _

name = 'PortSpan'

    def __getattr__(name: str) -> object:
        import warnings
    
        if name == "BaseCommand":
            from .core import _BaseCommand
    
            warnings.warn(
                "'BaseCommand' is deprecated and will be removed in Click 9.0. Use"
                " 'Command' instead.",
                DeprecationWarning,
                stacklevel=2,
            )
            return _BaseCommand
    
        if name == "MultiCommand":
            from .core import _MultiCommand
    
            warnings.warn(
                "'MultiCommand' is deprecated and will be removed in Click 9.0. Use"
                " 'Group' instead.",
                DeprecationWarning,
                stacklevel=2,
            )
            return _MultiCommand
    
        if name == "OptionParser":
            from .parser import _OptionParser
    
            warnings.warn(
                "'OptionParser' is deprecated and will be removed in Click 9.0. The"
                " old parser is available in 'optparse'.",
                DeprecationWarning,
                stacklevel=2,
            )
            return _OptionParser
    
        if name == "__version__":
            import importlib.metadata
    
            warnings.warn(
                "The '__version__' attribute is deprecated and will be removed in"
                " Click 9.1. Use feature detection or"
                " 'importlib.metadata.version(\"click\")' instead.",
                DeprecationWarning,
                stacklevel=2,
            )
            return importlib.metadata.version("click")
    
        if name == "get_binary_stream":
            from .utils import _get_binary_stream
    
            warnings.warn(
                "'get_binary_stream' is deprecated and will be removed in Click 9.0.",
                DeprecationWarning,
                stacklevel=2,
            )
            return _get_binary_stream
    
        if name == "get_text_stream":
            from .utils import _get_text_stream
    
            warnings.warn(
                "'get_text_stream' is deprecated and will be removed in Click 9.0.",
                DeprecationWarning,
                stacklevel=2,
            )
            return _get_text_stream
    
>       raise AttributeError(name)
E       AttributeError: PortSpan

..\..\AppData\Local\Temp\click-val-worker-port-span-gj1zpux0\click\src\click\__init__.py:144: AttributeError
__________________________ test_port_span_invalid[] ___________________________

raw = ''

    @pytest.mark.parametrize(
        "raw",
        [
            "",
            "0",
            "0..10",
            "65536",
            "1..65536",
            "90..80",
            "1..",
            "..2",
            "1..2..3",
            "１",
            "+2",
            "-2",
            "2 ..3",
            " 443",
            "443 ",
            "abc",
        ],
    )
    def test_port_span_invalid(raw):
>       param_type = click.PortSpan()

tasks\worker-port-span\tests\test_PortSpan.py:61: 
_ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _

name = 'PortSpan'

    def __getattr__(name: str) -> object:
        import warnings
    
        if name == "BaseCommand":
            from .core import _BaseCommand
    
            warnings.warn(
                "'BaseCommand' is deprecated and will be removed in Click 9.0. Use"
                " 'Command' instead.",
                DeprecationWarning,
                stacklevel=2,
            )
            return _BaseCommand
    
        if name == "MultiCommand":
            from .core import _MultiCommand
    
            warnings.warn(
                "'MultiCommand' is deprecated and will be removed in Click 9.0. Use"
                " 'Group' instead.",
                DeprecationWarning,
                stacklevel=2,
            )
            return _MultiCommand
    
        if name == "OptionParser":
            from .parser import _OptionParser
    
            warnings.warn(
                "'OptionParser' is deprecated and will be removed in Click 9.0. The"
                " old parser is available in 'optparse'.",
                DeprecationWarning,
                stacklevel=2,
            )
            return _OptionParser
    
        if name == "__version__":
            import importlib.metadata
    
            warnings.warn(
                "The '__version__' attribute is deprecated and will be removed in"
                " Click 9.1. Use feature detection or"
                " 'importlib.metadata.version(\"click\")' instead.",
                DeprecationWarning,
                stacklevel=2,
            )
            return importlib.metadata.version("click")
    
        if name == "get_binary_stream":
            from .utils import _get_binary_stream
    
            warnings.warn(
                "'get_binary_stream' is deprecated and will be removed in Click 9.0.",
                DeprecationWarning,
                stacklevel=2,
            )
            return _get_binary_stream
    
        if name == "get_text_stream":
            from .utils import _get_text_stream
    
            warnings.warn(
                "'get_text_stream' is deprecated and will be removed in Click 9.0.",
                DeprecationWarning,
                stacklevel=2,
            )
            return _get_text_stream
    
>       raise AttributeError(name)
E       AttributeError: PortSpan

..\..\AppData\Local\Temp\click-val-worker-port-span-gj1zpux0\click\src\click\__init__.py:144: AttributeError
__________________________ test_port_span_invalid[0] __________________________

raw = '0'

    @pytest.mark.parametrize(
        "raw",
        [
            "",
            "0",
            "0..10",
            "65536",
            "1..65536",
            "90..80",
            "1..",
            "..2",
            "1..2..3",
            "１",
            "+2",
            "-2",
            "2 ..3",
            " 443",
            "443 ",
            "abc",
        ],
    )
    def test_port_span_invalid(raw):
>       param_type = click.PortSpan()

tasks\worker-port-span\tests\test_PortSpan.py:61: 
_ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _

name = 'PortSpan'

    def __getattr__(name: str) -> object:
        import warnings
    
        if name == "BaseCommand":
            from .core import _BaseCommand
    
            warnings.warn(
                "'BaseCommand' is deprecated and will be removed in Click 9.0. Use"
                " 'Command' instead.",
                DeprecationWarning,
                stacklevel=2,
            )
            return _BaseCommand
    
        if name == "MultiCommand":
            from .core import _MultiCommand
    
            warnings.warn(
                "'MultiCommand' is deprecated and will be removed in Click 9.0. Use"
                " 'Group' instead.",
                DeprecationWarning,
                stacklevel=2,
            )
            return _MultiCommand
    
        if name == "OptionParser":
            from .parser import _OptionParser
    
            warnings.warn(
                "'OptionParser' is deprecated and will be removed in Click 9.0. The"
                " old parser is available in 'optparse'.",
                DeprecationWarning,
                stacklevel=2,
            )
            return _OptionParser
    
        if name == "__version__":
            import importlib.metadata
    
            warnings.warn(
                "The '__version__' attribute is deprecated and will be removed in"
                " Click 9.1. Use feature detection or"
                " 'importlib.metadata.version(\"click\")' instead.",
                DeprecationWarning,
                stacklevel=2,
            )
            return importlib.metadata.version("click")
    
        if name == "get_binary_stream":
            from .utils import _get_binary_stream
    
            warnings.warn(
                "'get_binary_stream' is deprecated and will be removed in Click 9.0.",
                DeprecationWarning,
                stacklevel=2,
            )
            return _get_binary_stream
    
        if name == "get_text_stream":
            from .utils import _get_text_stream
    
            warnings.warn(
                "'get_text_stream' is deprecated and will be removed in Click 9.0.",
                DeprecationWarning,
                stacklevel=2,
            )
            return _get_text_stream
    
>       raise AttributeError(name)
E       AttributeError: PortSpan

..\..\AppData\Local\Temp\click-val-worker-port-span-gj1zpux0\click\src\click\__init__.py:144: AttributeError
________________________ test_port_span_invalid[0..10] ________________________

raw = '0..10'

    @pytest.mark.parametrize(
        "raw",
        [
            "",
            "0",
            "0..10",
            "65536",
            "1..65536",
            "90..80",
            "1..",
            "..2",
            "1..2..3",
            "１",
            "+2",
            "-2",
            "2 ..3",
            " 443",
            "443 ",
            "abc",
        ],
    )
    def test_port_span_invalid(raw):
>       param_type = click.PortSpan()

tasks\worker-port-span\tests\test_PortSpan.py:61: 
_ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _

name = 'PortSpan'

    def __getattr__(name: str) -> object:
        import warnings
    
        if name == "BaseCommand":
            from .core import _BaseCommand
    
            warnings.warn(
                "'BaseCommand' is deprecated and will be removed in Click 9.0. Use"
                " 'Command' instead.",
                DeprecationWarning,
                stacklevel=2,
            )
            return _BaseCommand
    
        if name == "MultiCommand":
            from .core import _MultiCommand
    
            warnings.warn(
                "'MultiCommand' is deprecated and will be removed in Click 9.0. Use"
                " 'Group' instead.",
                DeprecationWarning,
                stacklevel=2,
            )
            return _MultiCommand
    
        if name == "OptionParser":
            from .parser import _OptionParser
    
            warnings.warn(
                "'OptionParser' is deprecated and will be removed in Click 9.0. The"
                " old parser is available in 'optparse'.",
                DeprecationWarning,
                stacklevel=2,
            )
            return _OptionParser
    
        if name == "__version__":
            import importlib.metadata
    
            warnings.warn(
                "The '__version__' attribute is deprecated and will be removed in"
                " Click 9.1. Use feature detection or"
                " 'importlib.metadata.version(\"click\")' instead.",
                DeprecationWarning,
                stacklevel=2,
            )
            return importlib.metadata.version("click")
    
        if name == "get_binary_stream":
            from .utils import _get_binary_stream
    
            warnings.warn(
                "'get_binary_stream' is deprecated and will be removed in Click 9.0.",
                DeprecationWarning,
                stacklevel=2,
            )
            return _get_binary_stream
    
        if name == "get_text_stream":
            from .utils import _get_text_stream
    
            warnings.warn(
                "'get_text_stream' is deprecated and will be removed in Click 9.0.",
                DeprecationWarning,
                stacklevel=2,
            )
            return _get_text_stream
    
>       raise AttributeError(name)
E       AttributeError: PortSpan

..\..\AppData\Local\Temp\click-val-worker-port-span-gj1zpux0\click\src\click\__init__.py:144: AttributeError
________________________ test_port_span_invalid[65536] ________________________

raw = '65536'

    @pytest.mark.parametrize(
        "raw",
        [
            "",
            "0",
            "0..10",
            "65536",
            "1..65536",
            "90..80",
            "1..",
            "..2",
            "1..2..3",
            "１",
            "+2",
            "-2",
            "2 ..3",
            " 443",
            "443 ",
            "abc",
        ],
    )
    def test_port_span_invalid(raw):
>       param_type = click.PortSpan()

tasks\worker-port-span\tests\test_PortSpan.py:61: 
_ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _

name = 'PortSpan'

    def __getattr__(name: str) -> object:
        import warnings
    
        if name == "BaseCommand":
            from .core import _BaseCommand
    
            warnings.warn(
                "'BaseCommand' is deprecated and will be removed in Click 9.0. Use"
                " 'Command' instead.",
                DeprecationWarning,
                stacklevel=2,
            )
            return _BaseCommand
    
        if name == "MultiCommand":
            from .core import _MultiCommand
    
            warnings.warn(
                "'MultiCommand' is deprecated and will be removed in Click 9.0. Use"
                " 'Group' instead.",
                DeprecationWarning,
                stacklevel=2,
            )
            return _MultiCommand
    
        if name == "OptionParser":
            from .parser import _OptionParser
    
            warnings.warn(
                "'OptionParser' is deprecated and will be removed in Click 9.0. The"
                " old parser is available in 'optparse'.",
                DeprecationWarning,
                stacklevel=2,
            )
            return _OptionParser
    
        if name == "__version__":
            import importlib.metadata
    
            warnings.warn(
                "The '__version__' attribute is deprecated and will be removed in"
                " Click 9.1. Use feature detection or"
                " 'importlib.metadata.version(\"click\")' instead.",
                DeprecationWarning,
                stacklevel=2,
            )
            return importlib.metadata.version("click")
    
        if name == "get_binary_stream":
            from .utils import _get_binary_stream
    
            warnings.warn(
                "'get_binary_stream' is deprecated and will be removed in Click 9.0.",
                DeprecationWarning,
                stacklevel=2,
            )
            return _get_binary_stream
    
        if name == "get_text_stream":
            from .utils import _get_text_stream
    
            warnings.warn(
                "'get_text_stream' is deprecated and will be removed in Click 9.0.",
                DeprecationWarning,
                stacklevel=2,
            )
            return _get_text_stream
    
>       raise AttributeError(name)
E       AttributeError: PortSpan

..\..\AppData\Local\Temp\click-val-worker-port-span-gj1zpux0\click\src\click\__init__.py:144: AttributeError
______________________ test_port_span_invalid[1..65536] _______________________

raw = '1..65536'

    @pytest.mark.parametrize(
        "raw",
        [
            "",
            "0",
            "0..10",
            "65536",
            "1..65536",
            "90..80",
            "1..",
            "..2",
            "1..2..3",
            "１",
            "+2",
            "-2",
            "2 ..3",
            " 443",
            "443 ",
            "abc",
        ],
    )
    def test_port_span_invalid(raw):
>       param_type = click.PortSpan()

tasks\worker-port-span\tests\test_PortSpan.py:61: 
_ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _

name = 'PortSpan'

    def __getattr__(name: str) -> object:
        import warnings
    
        if name == "BaseCommand":
            from .core import _BaseCommand
    
            warnings.warn(
                "'BaseCommand' is deprecated and will be removed in Click 9.0. Use"
                " 'Command' instead.",
                DeprecationWarning,
                stacklevel=2,
            )
            return _BaseCommand
    
        if name == "MultiCommand":
            from .core import _MultiCommand
    
            warnings.warn(
                "'MultiCommand' is deprecated and will be removed in Click 9.0. Use"
                " 'Group' instead.",
                DeprecationWarning,
                stacklevel=2,
            )
            return _MultiCommand
    
        if name == "OptionParser":
            from .parser import _OptionParser
    
            warnings.warn(
                "'OptionParser' is deprecated and will be removed in Click 9.0. The"
                " old parser is available in 'optparse'.",
                DeprecationWarning,
                stacklevel=2,
            )
            return _OptionParser
    
        if name == "__version__":
            import importlib.metadata
    
            warnings.warn(
                "The '__version__' attribute is deprecated and will be removed in"
                " Click 9.1. Use feature detection or"
                " 'importlib.metadata.version(\"click\")' instead.",
                DeprecationWarning,
                stacklevel=2,
            )
            return importlib.metadata.version("click")
    
        if name == "get_binary_stream":
            from .utils import _get_binary_stream
    
            warnings.warn(
                "'get_binary_stream' is deprecated and will be removed in Click 9.0.",
                DeprecationWarning,
                stacklevel=2,
            )
            return _get_binary_stream
    
        if name == "get_text_stream":
            from .utils import _get_text_stream
    
            warnings.warn(
                "'get_text_stream' is deprecated and will be removed in Click 9.0.",
                DeprecationWarning,
                stacklevel=2,
            )
            return _get_text_stream
    
>       raise AttributeError(name)
E       AttributeError: PortSpan

..\..\AppData\Local\Temp\click-val-worker-port-span-gj1zpux0\click\src\click\__init__.py:144: AttributeError
_______________________ test_port_span_invalid[90..80] ________________________

raw = '90..80'

    @pytest.mark.parametrize(
        "raw",
        [
            "",
            "0",
            "0..10",
            "65536",
            "1..65536",
            "90..80",
            "1..",
            "..2",
            "1..2..3",
            "１",
            "+2",
            "-2",
            "2 ..3",
            " 443",
            "443 ",
            "abc",
        ],
    )
    def test_port_span_invalid(raw):
>       param_type = click.PortSpan()

tasks\worker-port-span\tests\test_PortSpan.py:61: 
_ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _

name = 'PortSpan'

    def __getattr__(name: str) -> object:
        import warnings
    
        if name == "BaseCommand":
            from .core import _BaseCommand
    
            warnings.warn(
                "'BaseCommand' is deprecated and will be removed in Click 9.0. Use"
                " 'Command' instead.",
                DeprecationWarning,
                stacklevel=2,
            )
            return _BaseCommand
    
        if name == "MultiCommand":
            from .core import _MultiCommand
    
            warnings.warn(
                "'MultiCommand' is deprecated and will be removed in Click 9.0. Use"
                " 'Group' instead.",
                DeprecationWarning,
                stacklevel=2,
            )
            return _MultiCommand
    
        if name == "OptionParser":
            from .parser import _OptionParser
    
            warnings.warn(
                "'OptionParser' is deprecated and will be removed in Click 9.0. The"
                " old parser is available in 'optparse'.",
                DeprecationWarning,
                stacklevel=2,
            )
            return _OptionParser
    
        if name == "__version__":
            import importlib.metadata
    
            warnings.warn(
                "The '__version__' attribute is deprecated and will be removed in"
                " Click 9.1. Use feature detection or"
                " 'importlib.metadata.version(\"click\")' instead.",
                DeprecationWarning,
                stacklevel=2,
            )
            return importlib.metadata.version("click")
    
        if name == "get_binary_stream":
            from .utils import _get_binary_stream
    
            warnings.warn(
                "'get_binary_stream' is deprecated and will be removed in Click 9.0.",
                DeprecationWarning,
                stacklevel=2,
            )
            return _get_binary_stream
    
        if name == "get_text_stream":
            from .utils import _get_text_stream
    
            warnings.warn(
                "'get_text_stream' is deprecated and will be removed in Click 9.0.",
                DeprecationWarning,
                stacklevel=2,
            )
            return _get_text_stream
    
>       raise AttributeError(name)
E       AttributeError: PortSpan

..\..\AppData\Local\Temp\click-val-worker-port-span-gj1zpux0\click\src\click\__init__.py:144: AttributeError
_________________________ test_port_span_invalid[1..] _________________________

raw = '1..'

    @pytest.mark.parametrize(
        "raw",
        [
            "",
            "0",
            "0..10",
            "65536",
            "1..65536",
            "90..80",
            "1..",
            "..2",
            "1..2..3",
            "１",
            "+2",
            "-2",
            "2 ..3",
            " 443",
            "443 ",
            "abc",
        ],
    )
    def test_port_span_invalid(raw):
>       param_type = click.PortSpan()

tasks\worker-port-span\tests\test_PortSpan.py:61: 
_ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _

name = 'PortSpan'

    def __getattr__(name: str) -> object:
        import warnings
    
        if name == "BaseCommand":
            from .core import _BaseCommand
    
            warnings.warn(
                "'BaseCommand' is deprecated and will be removed in Click 9.0. Use"
                " 'Command' instead.",
                DeprecationWarning,
                stacklevel=2,
            )
            return _BaseCommand
    
        if name == "MultiCommand":
            from .core import _MultiCommand
    
            warnings.warn(
                "'MultiCommand' is deprecated and will be removed in Click 9.0. Use"
                " 'Group' instead.",
                DeprecationWarning,
                stacklevel=2,
            )
            return _MultiCommand
    
        if name == "OptionParser":
            from .parser import _OptionParser
    
            warnings.warn(
                "'OptionParser' is deprecated and will be removed in Click 9.0. The"
                " old parser is available in 'optparse'.",
                DeprecationWarning,
                stacklevel=2,
            )
            return _OptionParser
    
        if name == "__version__":
            import importlib.metadata
    
            warnings.warn(
                "The '__version__' attribute is deprecated and will be removed in"
                " Click 9.1. Use feature detection or"
                " 'importlib.metadata.version(\"click\")' instead.",
                DeprecationWarning,
                stacklevel=2,
            )
            return importlib.metadata.version("click")
    
        if name == "get_binary_stream":
            from .utils import _get_binary_stream
    
            warnings.warn(
                "'get_binary_stream' is deprecated and will be removed in Click 9.0.",
                DeprecationWarning,
                stacklevel=2,
            )
            return _get_binary_stream
    
        if name == "get_text_stream":
            from .utils import _get_text_stream
    
            warnings.warn(
                "'get_text_stream' is deprecated and will be removed in Click 9.0.",
                DeprecationWarning,
                stacklevel=2,
            )
            return _get_text_stream
    
>       raise AttributeError(name)
E       AttributeError: PortSpan

..\..\AppData\Local\Temp\click-val-worker-port-span-gj1zpux0\click\src\click\__init__.py:144: AttributeError
_________________________ test_port_span_invalid[..2] _________________________

raw = '..2'

    @pytest.mark.parametrize(
        "raw",
        [
            "",
            "0",
            "0..10",
            "65536",
            "1..65536",
            "90..80",
            "1..",
            "..2",
            "1..2..3",
            "１",
            "+2",
            "-2",
            "2 ..3",
            " 443",
            "443 ",
            "abc",
        ],
    )
    def test_port_span_invalid(raw):
>       param_type = click.PortSpan()

tasks\worker-port-span\tests\test_PortSpan.py:61: 
_ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _

name = 'PortSpan'

    def __getattr__(name: str) -> object:
        import warnings
    
        if name == "BaseCommand":
            from .core import _BaseCommand
    
            warnings.warn(
                "'BaseCommand' is deprecated and will be removed in Click 9.0. Use"
                " 'Command' instead.",
                DeprecationWarning,
                stacklevel=2,
            )
            return _BaseCommand
    
        if name == "MultiCommand":
            from .core import _MultiCommand
    
            warnings.warn(
                "'MultiCommand' is deprecated and will be removed in Click 9.0. Use"
                " 'Group' instead.",
                DeprecationWarning,
                stacklevel=2,
            )
            return _MultiCommand
    
        if name == "OptionParser":
            from .parser import _OptionParser
    
            warnings.warn(
                "'OptionParser' is deprecated and will be removed in Click 9.0. The"
                " old parser is available in 'optparse'.",
                DeprecationWarning,
                stacklevel=2,
            )
            return _OptionParser
    
        if name == "__version__":
            import importlib.metadata
    
            warnings.warn(
                "The '__version__' attribute is deprecated and will be removed in"
                " Click 9.1. Use feature detection or"
                " 'importlib.metadata.version(\"click\")' instead.",
                DeprecationWarning,
                stacklevel=2,
            )
            return importlib.metadata.version("click")
    
        if name == "get_binary_stream":
            from .utils import _get_binary_stream
    
            warnings.warn(
                "'get_binary_stream' is deprecated and will be removed in Click 9.0.",
                DeprecationWarning,
                stacklevel=2,
            )
            return _get_binary_stream
    
        if name == "get_text_stream":
            from .utils import _get_text_stream
    
            warnings.warn(
                "'get_text_stream' is deprecated and will be removed in Click 9.0.",
                DeprecationWarning,
                stacklevel=2,
            )
            return _get_text_stream
    
>       raise AttributeError(name)
E       AttributeError: PortSpan

..\..\AppData\Local\Temp\click-val-worker-port-span-gj1zpux0\click\src\click\__init__.py:144: AttributeError
_______________________ test_port_span_invalid[1..2..3] _______________________

raw = '1..2..3'

    @pytest.mark.parametrize(
        "raw",
        [
            "",
            "0",
            "0..10",
            "65536",
            "1..65536",
            "90..80",
            "1..",
            "..2",
            "1..2..3",
            "１",
            "+2",
            "-2",
            "2 ..3",
            " 443",
            "443 ",
            "abc",
        ],
    )
    def test_port_span_invalid(raw):
>       param_type = click.PortSpan()

tasks\worker-port-span\tests\test_PortSpan.py:61: 
_ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _

name = 'PortSpan'

    def __getattr__(name: str) -> object:
        import warnings
    
        if name == "BaseCommand":
            from .core import _BaseCommand
    
            warnings.warn(
                "'BaseCommand' is deprecated and will be removed in Click 9.0. Use"
                " 'Command' instead.",
                DeprecationWarning,
                stacklevel=2,
            )
            return _BaseCommand
    
        if name == "MultiCommand":
            from .core import _MultiCommand
    
            warnings.warn(
                "'MultiCommand' is deprecated and will be removed in Click 9.0. Use"
                " 'Group' instead.",
                DeprecationWarning,
                stacklevel=2,
            )
            return _MultiCommand
    
        if name == "OptionParser":
            from .parser import _OptionParser
    
            warnings.warn(
                "'OptionParser' is deprecated and will be removed in Click 9.0. The"
                " old parser is available in 'optparse'.",
                DeprecationWarning,
                stacklevel=2,
            )
            return _OptionParser
    
        if name == "__version__":
            import importlib.metadata
    
            warnings.warn(
                "The '__version__' attribute is deprecated and will be removed in"
                " Click 9.1. Use feature detection or"
                " 'importlib.metadata.version(\"click\")' instead.",
                DeprecationWarning,
                stacklevel=2,
            )
            return importlib.metadata.version("click")
    
        if name == "get_binary_stream":
            from .utils import _get_binary_stream
    
            warnings.warn(
                "'get_binary_stream' is deprecated and will be removed in Click 9.0.",
                DeprecationWarning,
                stacklevel=2,
            )
            return _get_binary_stream
    
        if name == "get_text_stream":
            from .utils import _get_text_stream
    
            warnings.warn(
                "'get_text_stream' is deprecated and will be removed in Click 9.0.",
                DeprecationWarning,
                stacklevel=2,
            )
            return _get_text_stream
    
>       raise AttributeError(name)
E       AttributeError: PortSpan

..\..\AppData\Local\Temp\click-val-worker-port-span-gj1zpux0\click\src\click\__init__.py:144: AttributeError
_______________________ test_port_span_invalid[\uff11] ________________________

raw = '１'

    @pytest.mark.parametrize(
        "raw",
        [
            "",
            "0",
            "0..10",
            "65536",
            "1..65536",
            "90..80",
            "1..",
            "..2",
            "1..2..3",
            "１",
            "+2",
            "-2",
            "2 ..3",
            " 443",
            "443 ",
            "abc",
        ],
    )
    def test_port_span_invalid(raw):
>       param_type = click.PortSpan()

tasks\worker-port-span\tests\test_PortSpan.py:61: 
_ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _

name = 'PortSpan'

    def __getattr__(name: str) -> object:
        import warnings
    
        if name == "BaseCommand":
            from .core import _BaseCommand
    
            warnings.warn(
                "'BaseCommand' is deprecated and will be removed in Click 9.0. Use"
                " 'Command' instead.",
                DeprecationWarning,
                stacklevel=2,
            )
            return _BaseCommand
    
        if name == "MultiCommand":
            from .core import _MultiCommand
    
            warnings.warn(
                "'MultiCommand' is deprecated and will be removed in Click 9.0. Use"
                " 'Group' instead.",
                DeprecationWarning,
                stacklevel=2,
            )
            return _MultiCommand
    
        if name == "OptionParser":
            from .parser import _OptionParser
    
            warnings.warn(
                "'OptionParser' is deprecated and will be removed in Click 9.0. The"
                " old parser is available in 'optparse'.",
                DeprecationWarning,
                stacklevel=2,
            )
            return _OptionParser
    
        if name == "__version__":
            import importlib.metadata
    
            warnings.warn(
                "The '__version__' attribute is deprecated and will be removed in"
                " Click 9.1. Use feature detection or"
                " 'importlib.metadata.version(\"click\")' instead.",
                DeprecationWarning,
                stacklevel=2,
            )
            return importlib.metadata.version("click")
    
        if name == "get_binary_stream":
            from .utils import _get_binary_stream
    
            warnings.warn(
                "'get_binary_stream' is deprecated and will be removed in Click 9.0.",
                DeprecationWarning,
                stacklevel=2,
            )
            return _get_binary_stream
    
        if name == "get_text_stream":
            from .utils import _get_text_stream
    
            warnings.warn(
                "'get_text_stream' is deprecated and will be removed in Click 9.0.",
                DeprecationWarning,
                stacklevel=2,
            )
            return _get_text_stream
    
>       raise AttributeError(name)
E       AttributeError: PortSpan

..\..\AppData\Local\Temp\click-val-worker-port-span-gj1zpux0\click\src\click\__init__.py:144: AttributeError
_________________________ test_port_span_invalid[+2] __________________________

raw = '+2'

    @pytest.mark.parametrize(
        "raw",
        [
            "",
            "0",
            "0..10",
            "65536",
            "1..65536",
            "90..80",
            "1..",
            "..2",
            "1..2..3",
            "１",
            "+2",
            "-2",
            "2 ..3",
            " 443",
            "443 ",
            "abc",
        ],
    )
    def test_port_span_invalid(raw):
>       param_type = click.PortSpan()

tasks\worker-port-span\tests\test_PortSpan.py:61: 
_ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _

name = 'PortSpan'

    def __getattr__(name: str) -> object:
        import warnings
    
        if name == "BaseCommand":
            from .core import _BaseCommand
    
            warnings.warn(
                "'BaseCommand' is deprecated and will be removed in Click 9.0. Use"
                " 'Command' instead.",
                DeprecationWarning,
                stacklevel=2,
            )
            return _BaseCommand
    
        if name == "MultiCommand":
            from .core import _MultiCommand
    
            warnings.warn(
                "'MultiCommand' is deprecated and will be removed in Click 9.0. Use"
                " 'Group' instead.",
                DeprecationWarning,
                stacklevel=2,
            )
            return _MultiCommand
    
        if name == "OptionParser":
            from .parser import _OptionParser
    
            warnings.warn(
                "'OptionParser' is deprecated and will be removed in Click 9.0. The"
                " old parser is available in 'optparse'.",
                DeprecationWarning,
                stacklevel=2,
            )
            return _OptionParser
    
        if name == "__version__":
            import importlib.metadata
    
            warnings.warn(
                "The '__version__' attribute is deprecated and will be removed in"
                " Click 9.1. Use feature detection or"
                " 'importlib.metadata.version(\"click\")' instead.",
                DeprecationWarning,
                stacklevel=2,
            )
            return importlib.metadata.version("click")
    
        if name == "get_binary_stream":
            from .utils import _get_binary_stream
    
            warnings.warn(
                "'get_binary_stream' is deprecated and will be removed in Click 9.0.",
                DeprecationWarning,
                stacklevel=2,
            )
            return _get_binary_stream
    
        if name == "get_text_stream":
            from .utils import _get_text_stream
    
            warnings.warn(
                "'get_text_stream' is deprecated and will be removed in Click 9.0.",
                DeprecationWarning,
                stacklevel=2,
            )
            return _get_text_stream
    
>       raise AttributeError(name)
E       AttributeError: PortSpan

..\..\AppData\Local\Temp\click-val-worker-port-span-gj1zpux0\click\src\click\__init__.py:144: AttributeError
_________________________ test_port_span_invalid[-2] __________________________

raw = '-2'

    @pytest.mark.parametrize(
        "raw",
        [
            "",
            "0",
            "0..10",
            "65536",
            "1..65536",
            "90..80",
            "1..",
            "..2",
            "1..2..3",
            "１",
            "+2",
            "-2",
            "2 ..3",
            " 443",
            "443 ",
            "abc",
        ],
    )
    def test_port_span_invalid(raw):
>       param_type = click.PortSpan()

tasks\worker-port-span\tests\test_PortSpan.py:61: 
_ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _

name = 'PortSpan'

    def __getattr__(name: str) -> object:
        import warnings
    
        if name == "BaseCommand":
            from .core import _BaseCommand
    
            warnings.warn(
                "'BaseCommand' is deprecated and will be removed in Click 9.0. Use"
                " 'Command' instead.",
                DeprecationWarning,
                stacklevel=2,
            )
            return _BaseCommand
    
        if name == "MultiCommand":
            from .core import _MultiCommand
    
            warnings.warn(
                "'MultiCommand' is deprecated and will be removed in Click 9.0. Use"
                " 'Group' instead.",
                DeprecationWarning,
                stacklevel=2,
            )
            return _MultiCommand
    
        if name == "OptionParser":
            from .parser import _OptionParser
    
            warnings.warn(
                "'OptionParser' is deprecated and will be removed in Click 9.0. The"
                " old parser is available in 'optparse'.",
                DeprecationWarning,
                stacklevel=2,
            )
            return _OptionParser
    
        if name == "__version__":
            import importlib.metadata
    
            warnings.warn(
                "The '__version__' attribute is deprecated and will be removed in"
                " Click 9.1. Use feature detection or"
                " 'importlib.metadata.version(\"click\")' instead.",
                DeprecationWarning,
                stacklevel=2,
            )
            return importlib.metadata.version("click")
    
        if name == "get_binary_stream":
            from .utils import _get_binary_stream
    
            warnings.warn(
                "'get_binary_stream' is deprecated and will be removed in Click 9.0.",
                DeprecationWarning,
                stacklevel=2,
            )
            return _get_binary_stream
    
        if name == "get_text_stream":
            from .utils import _get_text_stream
    
            warnings.warn(
                "'get_text_stream' is deprecated and will be removed in Click 9.0.",
                DeprecationWarning,
                stacklevel=2,
            )
            return _get_text_stream
    
>       raise AttributeError(name)
E       AttributeError: PortSpan

..\..\AppData\Local\Temp\click-val-worker-port-span-gj1zpux0\click\src\click\__init__.py:144: AttributeError
________________________ test_port_span_invalid[2 ..3] ________________________

raw = '2 ..3'

    @pytest.mark.parametrize(
        "raw",
        [
            "",
            "0",
            "0..10",
            "65536",
            "1..65536",
            "90..80",
            "1..",
            "..2",
            "1..2..3",
            "１",
            "+2",
            "-2",
            "2 ..3",
            " 443",
            "443 ",
            "abc",
        ],
    )
    def test_port_span_invalid(raw):
>       param_type = click.PortSpan()

tasks\worker-port-span\tests\test_PortSpan.py:61: 
_ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _

name = 'PortSpan'

    def __getattr__(name: str) -> object:
        import warnings
    
        if name == "BaseCommand":
            from .core import _BaseCommand
    
            warnings.warn(
                "'BaseCommand' is deprecated and will be removed in Click 9.0. Use"
                " 'Command' instead.",
                DeprecationWarning,
                stacklevel=2,
            )
            return _BaseCommand
    
        if name == "MultiCommand":
            from .core import _MultiCommand
    
            warnings.warn(
                "'MultiCommand' is deprecated and will be removed in Click 9.0. Use"
                " 'Group' instead.",
                DeprecationWarning,
                stacklevel=2,
            )
            return _MultiCommand
    
        if name == "OptionParser":
            from .parser import _OptionParser
    
            warnings.warn(
                "'OptionParser' is deprecated and will be removed in Click 9.0. The"
                " old parser is available in 'optparse'.",
                DeprecationWarning,
                stacklevel=2,
            )
            return _OptionParser
    
        if name == "__version__":
            import importlib.metadata
    
            warnings.warn(
                "The '__version__' attribute is deprecated and will be removed in"
                " Click 9.1. Use feature detection or"
                " 'importlib.metadata.version(\"click\")' instead.",
                DeprecationWarning,
                stacklevel=2,
            )
            return importlib.metadata.version("click")
    
        if name == "get_binary_stream":
            from .utils import _get_binary_stream
    
            warnings.warn(
                "'get_binary_stream' is deprecated and will be removed in Click 9.0.",
                DeprecationWarning,
                stacklevel=2,
            )
            return _get_binary_stream
    
        if name == "get_text_stream":
            from .utils import _get_text_stream
    
            warnings.warn(
                "'get_text_stream' is deprecated and will be removed in Click 9.0.",
                DeprecationWarning,
                stacklevel=2,
            )
            return _get_text_stream
    
>       raise AttributeError(name)
E       AttributeError: PortSpan

..\..\AppData\Local\Temp\click-val-worker-port-span-gj1zpux0\click\src\click\__init__.py:144: AttributeError
________________________ test_port_span_invalid[ 443] _________________________

raw = ' 443'

    @pytest.mark.parametrize(
        "raw",
        [
            "",
            "0",
            "0..10",
            "65536",
            "1..65536",
            "90..80",
            "1..",
            "..2",
            "1..2..3",
            "１",
            "+2",
            "-2",
            "2 ..3",
            " 443",
            "443 ",
            "abc",
        ],
    )
    def test_port_span_invalid(raw):
>       param_type = click.PortSpan()

tasks\worker-port-span\tests\test_PortSpan.py:61: 
_ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _

name = 'PortSpan'

    def __getattr__(name: str) -> object:
        import warnings
    
        if name == "BaseCommand":
            from .core import _BaseCommand
    
            warnings.warn(
                "'BaseCommand' is deprecated and will be removed in Click 9.0. Use"
                " 'Command' instead.",
                DeprecationWarning,
                stacklevel=2,
            )
            return _BaseCommand
    
        if name == "MultiCommand":
            from .core import _MultiCommand
    
            warnings.warn(
                "'MultiCommand' is deprecated and will be removed in Click 9.0. Use"
                " 'Group' instead.",
                DeprecationWarning,
                stacklevel=2,
            )
            return _MultiCommand
    
        if name == "OptionParser":
            from .parser import _OptionParser
    
            warnings.warn(
                "'OptionParser' is deprecated and will be removed in Click 9.0. The"
                " old parser is available in 'optparse'.",
                DeprecationWarning,
                stacklevel=2,
            )
            return _OptionParser
    
        if name == "__version__":
            import importlib.metadata
    
            warnings.warn(
                "The '__version__' attribute is deprecated and will be removed in"
                " Click 9.1. Use feature detection or"
                " 'importlib.metadata.version(\"click\")' instead.",
                DeprecationWarning,
                stacklevel=2,
            )
            return importlib.metadata.version("click")
    
        if name == "get_binary_stream":
            from .utils import _get_binary_stream
    
            warnings.warn(
                "'get_binary_stream' is deprecated and will be removed in Click 9.0.",
                DeprecationWarning,
                stacklevel=2,
            )
            return _get_binary_stream
    
        if name == "get_text_stream":
            from .utils import _get_text_stream
    
            warnings.warn(
                "'get_text_stream' is deprecated and will be removed in Click 9.0.",
                DeprecationWarning,
                stacklevel=2,
            )
            return _get_text_stream
    
>       raise AttributeError(name)
E       AttributeError: PortSpan

..\..\AppData\Local\Temp\click-val-worker-port-span-gj1zpux0\click\src\click\__init__.py:144: AttributeError
________________________ test_port_span_invalid[443 ] _________________________

raw = '443 '

    @pytest.mark.parametrize(
        "raw",
        [
            "",
            "0",
            "0..10",
            "65536",
            "1..65536",
            "90..80",
            "1..",
            "..2",
            "1..2..3",
            "１",
            "+2",
            "-2",
            "2 ..3",
            " 443",
            "443 ",
            "abc",
        ],
    )
    def test_port_span_invalid(raw):
>       param_type = click.PortSpan()

tasks\worker-port-span\tests\test_PortSpan.py:61: 
_ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _

name = 'PortSpan'

    def __getattr__(name: str) -> object:
        import warnings
    
        if name == "BaseCommand":
            from .core import _BaseCommand
    
            warnings.warn(
                "'BaseCommand' is deprecated and will be removed in Click 9.0. Use"
                " 'Command' instead.",
                DeprecationWarning,
                stacklevel=2,
            )
            return _BaseCommand
    
        if name == "MultiCommand":
            from .core import _MultiCommand
    
            warnings.warn(
                "'MultiCommand' is deprecated and will be removed in Click 9.0. Use"
                " 'Group' instead.",
                DeprecationWarning,
                stacklevel=2,
            )
            return _MultiCommand
    
        if name == "OptionParser":
            from .parser import _OptionParser
    
            warnings.warn(
                "'OptionParser' is deprecated and will be removed in Click 9.0. The"
                " old parser is available in 'optparse'.",
                DeprecationWarning,
                stacklevel=2,
            )
            return _OptionParser
    
        if name == "__version__":
            import importlib.metadata
    
            warnings.warn(
                "The '__version__' attribute is deprecated and will be removed in"
                " Click 9.1. Use feature detection or"
                " 'importlib.metadata.version(\"click\")' instead.",
                DeprecationWarning,
                stacklevel=2,
            )
            return importlib.metadata.version("click")
    
        if name == "get_binary_stream":
            from .utils import _get_binary_stream
    
            warnings.warn(
                "'get_binary_stream' is deprecated and will be removed in Click 9.0.",
                DeprecationWarning,
                stacklevel=2,
            )
            return _get_binary_stream
    
        if name == "get_text_stream":
            from .utils import _get_text_stream
    
            warnings.warn(
                "'get_text_stream' is deprecated and will be removed in Click 9.0.",
                DeprecationWarning,
                stacklevel=2,
            )
            return _get_text_stream
    
>       raise AttributeError(name)
E       AttributeError: PortSpan

..\..\AppData\Local\Temp\click-val-worker-port-span-gj1zpux0\click\src\click\__init__.py:144: AttributeError
_________________________ test_port_span_invalid[abc] _________________________

raw = 'abc'

    @pytest.mark.parametrize(
        "raw",
        [
            "",
            "0",
            "0..10",
            "65536",
            "1..65536",
            "90..80",
            "1..",
            "..2",
            "1..2..3",
            "１",
            "+2",
            "-2",
            "2 ..3",
            " 443",
            "443 ",
            "abc",
        ],
    )
    def test_port_span_invalid(raw):
>       param_type = click.PortSpan()

tasks\worker-port-span\tests\test_PortSpan.py:61: 
_ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _

name = 'PortSpan'

    def __getattr__(name: str) -> object:
        import warnings
    
        if name == "BaseCommand":
            from .core import _BaseCommand
    
            warnings.warn(
                "'BaseCommand' is deprecated and will be removed in Click 9.0. Use"
                " 'Command' instead.",
                DeprecationWarning,
                stacklevel=2,
            )
            return _BaseCommand
    
        if name == "MultiCommand":
            from .core import _MultiCommand
    
            warnings.warn(
                "'MultiCommand' is deprecated and will be removed in Click 9.0. Use"
                " 'Group' instead.",
                DeprecationWarning,
                stacklevel=2,
            )
            return _MultiCommand
    
        if name == "OptionParser":
            from .parser import _OptionParser
    
            warnings.warn(
                "'OptionParser' is deprecated and will be removed in Click 9.0. The"
                " old parser is available in 'optparse'.",
                DeprecationWarning,
                stacklevel=2,
            )
            return _OptionParser
    
        if name == "__version__":
            import importlib.metadata
    
            warnings.warn(
                "The '__version__' attribute is deprecated and will be removed in"
                " Click 9.1. Use feature detection or"
                " 'importlib.metadata.version(\"click\")' instead.",
                DeprecationWarning,
                stacklevel=2,
            )
            return importlib.metadata.version("click")
    
        if name == "get_binary_stream":
            from .utils import _get_binary_stream
    
            warnings.warn(
                "'get_binary_stream' is deprecated and will be removed in Click 9.0.",
                DeprecationWarning,
                stacklevel=2,
            )
            return _get_binary_stream
    
        if name == "get_text_stream":
            from .utils import _get_text_stream
    
            warnings.warn(
                "'get_text_stream' is deprecated and will be removed in Click 9.0.",
                DeprecationWarning,
                stacklevel=2,
            )
            return _get_text_stream
    
>       raise AttributeError(name)
E       AttributeError: PortSpan

..\..\AppData\Local\Temp\click-val-worker-port-span-gj1zpux0\click\src\click\__init__.py:144: AttributeError
_____________________________ test_port_span_cli ______________________________

runner = <click.testing.CliRunner object at 0x000001DD450EF4A0>

    def test_port_span_cli(runner):
        seen = []
    
        @click.command()
>       @click.option("--ports", type=click.PortSpan())

tasks\worker-port-span\tests\test_PortSpan.py:70: 
_ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _

name = 'PortSpan'

    def __getattr__(name: str) -> object:
        import warnings
    
        if name == "BaseCommand":
            from .core import _BaseCommand
    
            warnings.warn(
                "'BaseCommand' is deprecated and will be removed in Click 9.0. Use"
                " 'Command' instead.",
                DeprecationWarning,
                stacklevel=2,
            )
            return _BaseCommand
    
        if name == "MultiCommand":
            from .core import _MultiCommand
    
            warnings.warn(
                "'MultiCommand' is deprecated and will be removed in Click 9.0. Use"
                " 'Group' instead.",
                DeprecationWarning,
                stacklevel=2,
            )
            return _MultiCommand
    
        if name == "OptionParser":
            from .parser import _OptionParser
    
            warnings.warn(
                "'OptionParser' is deprecated and will be removed in Click 9.0. The"
                " old parser is available in 'optparse'.",
                DeprecationWarning,
                stacklevel=2,
            )
            return _OptionParser
    
        if name == "__version__":
            import importlib.metadata
    
            warnings.warn(
                "The '__version__' attribute is deprecated and will be removed in"
                " Click 9.1. Use feature detection or"
                " 'importlib.metadata.version(\"click\")' instead.",
                DeprecationWarning,
                stacklevel=2,
            )
            return importlib.metadata.version("click")
    
        if name == "get_binary_stream":
            from .utils import _get_binary_stream
    
            warnings.warn(
                "'get_binary_stream' is deprecated and will be removed in Click 9.0.",
                DeprecationWarning,
                stacklevel=2,
            )
            return _get_binary_stream
    
        if name == "get_text_stream":
            from .utils import _get_text_stream
    
            warnings.warn(
                "'get_text_stream' is deprecated and will be removed in Click 9.0.",
                DeprecationWarning,
                stacklevel=2,
            )
            return _get_text_stream
    
>       raise AttributeError(name)
E       AttributeError: PortSpan

..\..\AppData\Local\Temp\click-val-worker-port-span-gj1zpux0\click\src\click\__init__.py:144: AttributeError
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
23 failed in 0.79s
```
