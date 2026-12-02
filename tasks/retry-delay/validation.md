# Validation Report: `retry-delay` (`click.DurationSeconds`)

- **Generated (UTC):** 2026-12-02T08:46:45Z
- **Click Version / Commit:** `8.5.1` (`cf19179e8e2fd54c601378cec9e0d21bb12b6fb1`)
- **Solution Patch Present:** `True`
- **Overall Status:** **PASSED**

## Check Summary

| Check | Status | Exit Code | Summary |
| --- | --- | --- | --- |
| Pre-patch feature tests | `FAIL_AS_EXPECTED` | `1` | 40 failed in 1.12s |
| Post-patch feature tests | `PASS` | `0` | 40 passed in 0.09s |
| Click regression suite | `PASS` | `0` | 2399 passed, 108 skipped, 31000 deselected, 1 xfailed in 9.76s |

## Recorded Outputs

### 1. Pre-patch Feature Tests (Baseline)
Command: `PYTHONPATH=<click>/src python -m pytest -p no:asyncio -q tasks/retry-delay/tests`
```text
FFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFF                                 [100%]
================================== FAILURES ===================================
__________________ test_duration_seconds_valid[1h2m3s-3723] ___________________

raw = '1h2m3s', expected = 3723

    @pytest.mark.parametrize(
        ("raw", "expected"),
        [
            ("1h2m3s", 3723),
            ("02m", 120),
            ("1h5s", 3605),
            ("0s", 0),
            ("90m", 5400),
            ("0h", 0),
            ("00m", 0),
            ("1h", 3600),
            ("1h2m", 3720),
            ("2m3s", 123),
            ("120s", 120),
            ("00h00m00s", 0),
            ("1h90m100s", 9100),
        ],
    )
    def test_duration_seconds_valid(raw, expected):
>       param_type = click.DurationSeconds()

tasks\retry-delay\tests\test_DurationSeconds.py:31: 
_ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _

name = 'DurationSeconds'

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
E       AttributeError: DurationSeconds

..\..\AppData\Local\Temp\click-val-retry-delay-w8isn8v8\click\src\click\__init__.py:144: AttributeError
____________________ test_duration_seconds_valid[02m-120] _____________________

raw = '02m', expected = 120

    @pytest.mark.parametrize(
        ("raw", "expected"),
        [
            ("1h2m3s", 3723),
            ("02m", 120),
            ("1h5s", 3605),
            ("0s", 0),
            ("90m", 5400),
            ("0h", 0),
            ("00m", 0),
            ("1h", 3600),
            ("1h2m", 3720),
            ("2m3s", 123),
            ("120s", 120),
            ("00h00m00s", 0),
            ("1h90m100s", 9100),
        ],
    )
    def test_duration_seconds_valid(raw, expected):
>       param_type = click.DurationSeconds()

tasks\retry-delay\tests\test_DurationSeconds.py:31: 
_ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _

name = 'DurationSeconds'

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
E       AttributeError: DurationSeconds

..\..\AppData\Local\Temp\click-val-retry-delay-w8isn8v8\click\src\click\__init__.py:144: AttributeError
___________________ test_duration_seconds_valid[1h5s-3605] ____________________

raw = '1h5s', expected = 3605

    @pytest.mark.parametrize(
        ("raw", "expected"),
        [
            ("1h2m3s", 3723),
            ("02m", 120),
            ("1h5s", 3605),
            ("0s", 0),
            ("90m", 5400),
            ("0h", 0),
            ("00m", 0),
            ("1h", 3600),
            ("1h2m", 3720),
            ("2m3s", 123),
            ("120s", 120),
            ("00h00m00s", 0),
            ("1h90m100s", 9100),
        ],
    )
    def test_duration_seconds_valid(raw, expected):
>       param_type = click.DurationSeconds()

tasks\retry-delay\tests\test_DurationSeconds.py:31: 
_ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _

name = 'DurationSeconds'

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
E       AttributeError: DurationSeconds

..\..\AppData\Local\Temp\click-val-retry-delay-w8isn8v8\click\src\click\__init__.py:144: AttributeError
______________________ test_duration_seconds_valid[0s-0] ______________________

raw = '0s', expected = 0

    @pytest.mark.parametrize(
        ("raw", "expected"),
        [
            ("1h2m3s", 3723),
            ("02m", 120),
            ("1h5s", 3605),
            ("0s", 0),
            ("90m", 5400),
            ("0h", 0),
            ("00m", 0),
            ("1h", 3600),
            ("1h2m", 3720),
            ("2m3s", 123),
            ("120s", 120),
            ("00h00m00s", 0),
            ("1h90m100s", 9100),
        ],
    )
    def test_duration_seconds_valid(raw, expected):
>       param_type = click.DurationSeconds()

tasks\retry-delay\tests\test_DurationSeconds.py:31: 
_ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _

name = 'DurationSeconds'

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
E       AttributeError: DurationSeconds

..\..\AppData\Local\Temp\click-val-retry-delay-w8isn8v8\click\src\click\__init__.py:144: AttributeError
____________________ test_duration_seconds_valid[90m-5400] ____________________

raw = '90m', expected = 5400

    @pytest.mark.parametrize(
        ("raw", "expected"),
        [
            ("1h2m3s", 3723),
            ("02m", 120),
            ("1h5s", 3605),
            ("0s", 0),
            ("90m", 5400),
            ("0h", 0),
            ("00m", 0),
            ("1h", 3600),
            ("1h2m", 3720),
            ("2m3s", 123),
            ("120s", 120),
            ("00h00m00s", 0),
            ("1h90m100s", 9100),
        ],
    )
    def test_duration_seconds_valid(raw, expected):
>       param_type = click.DurationSeconds()

tasks\retry-delay\tests\test_DurationSeconds.py:31: 
_ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _

name = 'DurationSeconds'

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
E       AttributeError: DurationSeconds

..\..\AppData\Local\Temp\click-val-retry-delay-w8isn8v8\click\src\click\__init__.py:144: AttributeError
______________________ test_duration_seconds_valid[0h-0] ______________________

raw = '0h', expected = 0

    @pytest.mark.parametrize(
        ("raw", "expected"),
        [
            ("1h2m3s", 3723),
            ("02m", 120),
            ("1h5s", 3605),
            ("0s", 0),
            ("90m", 5400),
            ("0h", 0),
            ("00m", 0),
            ("1h", 3600),
            ("1h2m", 3720),
            ("2m3s", 123),
            ("120s", 120),
            ("00h00m00s", 0),
            ("1h90m100s", 9100),
        ],
    )
    def test_duration_seconds_valid(raw, expected):
>       param_type = click.DurationSeconds()

tasks\retry-delay\tests\test_DurationSeconds.py:31: 
_ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _

name = 'DurationSeconds'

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
E       AttributeError: DurationSeconds

..\..\AppData\Local\Temp\click-val-retry-delay-w8isn8v8\click\src\click\__init__.py:144: AttributeError
_____________________ test_duration_seconds_valid[00m-0] ______________________

raw = '00m', expected = 0

    @pytest.mark.parametrize(
        ("raw", "expected"),
        [
            ("1h2m3s", 3723),
            ("02m", 120),
            ("1h5s", 3605),
            ("0s", 0),
            ("90m", 5400),
            ("0h", 0),
            ("00m", 0),
            ("1h", 3600),
            ("1h2m", 3720),
            ("2m3s", 123),
            ("120s", 120),
            ("00h00m00s", 0),
            ("1h90m100s", 9100),
        ],
    )
    def test_duration_seconds_valid(raw, expected):
>       param_type = click.DurationSeconds()

tasks\retry-delay\tests\test_DurationSeconds.py:31: 
_ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _

name = 'DurationSeconds'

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
E       AttributeError: DurationSeconds

..\..\AppData\Local\Temp\click-val-retry-delay-w8isn8v8\click\src\click\__init__.py:144: AttributeError
____________________ test_duration_seconds_valid[1h-3600] _____________________

raw = '1h', expected = 3600

    @pytest.mark.parametrize(
        ("raw", "expected"),
        [
            ("1h2m3s", 3723),
            ("02m", 120),
            ("1h5s", 3605),
            ("0s", 0),
            ("90m", 5400),
            ("0h", 0),
            ("00m", 0),
            ("1h", 3600),
            ("1h2m", 3720),
            ("2m3s", 123),
            ("120s", 120),
            ("00h00m00s", 0),
            ("1h90m100s", 9100),
        ],
    )
    def test_duration_seconds_valid(raw, expected):
>       param_type = click.DurationSeconds()

tasks\retry-delay\tests\test_DurationSeconds.py:31: 
_ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _

name = 'DurationSeconds'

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
E       AttributeError: DurationSeconds

..\..\AppData\Local\Temp\click-val-retry-delay-w8isn8v8\click\src\click\__init__.py:144: AttributeError
___________________ test_duration_seconds_valid[1h2m-3720] ____________________

raw = '1h2m', expected = 3720

    @pytest.mark.parametrize(
        ("raw", "expected"),
        [
            ("1h2m3s", 3723),
            ("02m", 120),
            ("1h5s", 3605),
            ("0s", 0),
            ("90m", 5400),
            ("0h", 0),
            ("00m", 0),
            ("1h", 3600),
            ("1h2m", 3720),
            ("2m3s", 123),
            ("120s", 120),
            ("00h00m00s", 0),
            ("1h90m100s", 9100),
        ],
    )
    def test_duration_seconds_valid(raw, expected):
>       param_type = click.DurationSeconds()

tasks\retry-delay\tests\test_DurationSeconds.py:31: 
_ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _

name = 'DurationSeconds'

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
E       AttributeError: DurationSeconds

..\..\AppData\Local\Temp\click-val-retry-delay-w8isn8v8\click\src\click\__init__.py:144: AttributeError
____________________ test_duration_seconds_valid[2m3s-123] ____________________

raw = '2m3s', expected = 123

    @pytest.mark.parametrize(
        ("raw", "expected"),
        [
            ("1h2m3s", 3723),
            ("02m", 120),
            ("1h5s", 3605),
            ("0s", 0),
            ("90m", 5400),
            ("0h", 0),
            ("00m", 0),
            ("1h", 3600),
            ("1h2m", 3720),
            ("2m3s", 123),
            ("120s", 120),
            ("00h00m00s", 0),
            ("1h90m100s", 9100),
        ],
    )
    def test_duration_seconds_valid(raw, expected):
>       param_type = click.DurationSeconds()

tasks\retry-delay\tests\test_DurationSeconds.py:31: 
_ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _

name = 'DurationSeconds'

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
E       AttributeError: DurationSeconds

..\..\AppData\Local\Temp\click-val-retry-delay-w8isn8v8\click\src\click\__init__.py:144: AttributeError
____________________ test_duration_seconds_valid[120s-120] ____________________

raw = '120s', expected = 120

    @pytest.mark.parametrize(
        ("raw", "expected"),
        [
            ("1h2m3s", 3723),
            ("02m", 120),
            ("1h5s", 3605),
            ("0s", 0),
            ("90m", 5400),
            ("0h", 0),
            ("00m", 0),
            ("1h", 3600),
            ("1h2m", 3720),
            ("2m3s", 123),
            ("120s", 120),
            ("00h00m00s", 0),
            ("1h90m100s", 9100),
        ],
    )
    def test_duration_seconds_valid(raw, expected):
>       param_type = click.DurationSeconds()

tasks\retry-delay\tests\test_DurationSeconds.py:31: 
_ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _

name = 'DurationSeconds'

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
E       AttributeError: DurationSeconds

..\..\AppData\Local\Temp\click-val-retry-delay-w8isn8v8\click\src\click\__init__.py:144: AttributeError
__________________ test_duration_seconds_valid[00h00m00s-0] ___________________

raw = '00h00m00s', expected = 0

    @pytest.mark.parametrize(
        ("raw", "expected"),
        [
            ("1h2m3s", 3723),
            ("02m", 120),
            ("1h5s", 3605),
            ("0s", 0),
            ("90m", 5400),
            ("0h", 0),
            ("00m", 0),
            ("1h", 3600),
            ("1h2m", 3720),
            ("2m3s", 123),
            ("120s", 120),
            ("00h00m00s", 0),
            ("1h90m100s", 9100),
        ],
    )
    def test_duration_seconds_valid(raw, expected):
>       param_type = click.DurationSeconds()

tasks\retry-delay\tests\test_DurationSeconds.py:31: 
_ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _

name = 'DurationSeconds'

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
E       AttributeError: DurationSeconds

..\..\AppData\Local\Temp\click-val-retry-delay-w8isn8v8\click\src\click\__init__.py:144: AttributeError
_________________ test_duration_seconds_valid[1h90m100s-9100] _________________

raw = '1h90m100s', expected = 9100

    @pytest.mark.parametrize(
        ("raw", "expected"),
        [
            ("1h2m3s", 3723),
            ("02m", 120),
            ("1h5s", 3605),
            ("0s", 0),
            ("90m", 5400),
            ("0h", 0),
            ("00m", 0),
            ("1h", 3600),
            ("1h2m", 3720),
            ("2m3s", 123),
            ("120s", 120),
            ("00h00m00s", 0),
            ("1h90m100s", 9100),
        ],
    )
    def test_duration_seconds_valid(raw, expected):
>       param_type = click.DurationSeconds()

tasks\retry-delay\tests\test_DurationSeconds.py:31: 
_ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _

name = 'DurationSeconds'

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
E       AttributeError: DurationSeconds

..\..\AppData\Local\Temp\click-val-retry-delay-w8isn8v8\click\src\click\__init__.py:144: AttributeError
_________________________ test_duration_seconds_none __________________________

    def test_duration_seconds_none():
>       param_type = click.DurationSeconds()

tasks\retry-delay\tests\test_DurationSeconds.py:41: 
_ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _

name = 'DurationSeconds'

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
E       AttributeError: DurationSeconds

..\..\AppData\Local\Temp\click-val-retry-delay-w8isn8v8\click\src\click\__init__.py:144: AttributeError
_______________________ test_duration_seconds_invalid[] _______________________

raw = ''

    @pytest.mark.parametrize(
        "raw",
        [
            "",
            "1s2m",
            "2m1m",
            "1h1h",
            "2m1h",
            "3s1h",
            "15",
            "0",
            "1h2",
            "-3s",
            "+3s",
            "1h-2m",
            " 2m",
            "2m ",
            "1h 2m",
            "2m\n",
            "1H",
            "2M",
            "3S",
            "٣s",
            "h",
            "m",
            "s",
            "1.5h",
            "1_0s",
        ],
    )
    def test_duration_seconds_invalid(raw):
>       param_type = click.DurationSeconds()

tasks\retry-delay\tests\test_DurationSeconds.py:76: 
_ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _

name = 'DurationSeconds'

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
E       AttributeError: DurationSeconds

..\..\AppData\Local\Temp\click-val-retry-delay-w8isn8v8\click\src\click\__init__.py:144: AttributeError
_____________________ test_duration_seconds_invalid[1s2m] _____________________

raw = '1s2m'

    @pytest.mark.parametrize(
        "raw",
        [
            "",
            "1s2m",
            "2m1m",
            "1h1h",
            "2m1h",
            "3s1h",
            "15",
            "0",
            "1h2",
            "-3s",
            "+3s",
            "1h-2m",
            " 2m",
            "2m ",
            "1h 2m",
            "2m\n",
            "1H",
            "2M",
            "3S",
            "٣s",
            "h",
            "m",
            "s",
            "1.5h",
            "1_0s",
        ],
    )
    def test_duration_seconds_invalid(raw):
>       param_type = click.DurationSeconds()

tasks\retry-delay\tests\test_DurationSeconds.py:76: 
_ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _

name = 'DurationSeconds'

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
E       AttributeError: DurationSeconds

..\..\AppData\Local\Temp\click-val-retry-delay-w8isn8v8\click\src\click\__init__.py:144: AttributeError
_____________________ test_duration_seconds_invalid[2m1m] _____________________

raw = '2m1m'

    @pytest.mark.parametrize(
        "raw",
        [
            "",
            "1s2m",
            "2m1m",
            "1h1h",
            "2m1h",
            "3s1h",
            "15",
            "0",
            "1h2",
            "-3s",
            "+3s",
            "1h-2m",
            " 2m",
            "2m ",
            "1h 2m",
            "2m\n",
            "1H",
            "2M",
            "3S",
            "٣s",
            "h",
            "m",
            "s",
            "1.5h",
            "1_0s",
        ],
    )
    def test_duration_seconds_invalid(raw):
>       param_type = click.DurationSeconds()

tasks\retry-delay\tests\test_DurationSeconds.py:76: 
_ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _

name = 'DurationSeconds'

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
E       AttributeError: DurationSeconds

..\..\AppData\Local\Temp\click-val-retry-delay-w8isn8v8\click\src\click\__init__.py:144: AttributeError
_____________________ test_duration_seconds_invalid[1h1h] _____________________

raw = '1h1h'

    @pytest.mark.parametrize(
        "raw",
        [
            "",
            "1s2m",
            "2m1m",
            "1h1h",
            "2m1h",
            "3s1h",
            "15",
            "0",
            "1h2",
            "-3s",
            "+3s",
            "1h-2m",
            " 2m",
            "2m ",
            "1h 2m",
            "2m\n",
            "1H",
            "2M",
            "3S",
            "٣s",
            "h",
            "m",
            "s",
            "1.5h",
            "1_0s",
        ],
    )
    def test_duration_seconds_invalid(raw):
>       param_type = click.DurationSeconds()

tasks\retry-delay\tests\test_DurationSeconds.py:76: 
_ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _

name = 'DurationSeconds'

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
E       AttributeError: DurationSeconds

..\..\AppData\Local\Temp\click-val-retry-delay-w8isn8v8\click\src\click\__init__.py:144: AttributeError
_____________________ test_duration_seconds_invalid[2m1h] _____________________

raw = '2m1h'

    @pytest.mark.parametrize(
        "raw",
        [
            "",
            "1s2m",
            "2m1m",
            "1h1h",
            "2m1h",
            "3s1h",
            "15",
            "0",
            "1h2",
            "-3s",
            "+3s",
            "1h-2m",
            " 2m",
            "2m ",
            "1h 2m",
            "2m\n",
            "1H",
            "2M",
            "3S",
            "٣s",
            "h",
            "m",
            "s",
            "1.5h",
            "1_0s",
        ],
    )
    def test_duration_seconds_invalid(raw):
>       param_type = click.DurationSeconds()

tasks\retry-delay\tests\test_DurationSeconds.py:76: 
_ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _

name = 'DurationSeconds'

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
E       AttributeError: DurationSeconds

..\..\AppData\Local\Temp\click-val-retry-delay-w8isn8v8\click\src\click\__init__.py:144: AttributeError
_____________________ test_duration_seconds_invalid[3s1h] _____________________

raw = '3s1h'

    @pytest.mark.parametrize(
        "raw",
        [
            "",
            "1s2m",
            "2m1m",
            "1h1h",
            "2m1h",
            "3s1h",
            "15",
            "0",
            "1h2",
            "-3s",
            "+3s",
            "1h-2m",
            " 2m",
            "2m ",
            "1h 2m",
            "2m\n",
            "1H",
            "2M",
            "3S",
            "٣s",
            "h",
            "m",
            "s",
            "1.5h",
            "1_0s",
        ],
    )
    def test_duration_seconds_invalid(raw):
>       param_type = click.DurationSeconds()

tasks\retry-delay\tests\test_DurationSeconds.py:76: 
_ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _

name = 'DurationSeconds'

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
E       AttributeError: DurationSeconds

..\..\AppData\Local\Temp\click-val-retry-delay-w8isn8v8\click\src\click\__init__.py:144: AttributeError
______________________ test_duration_seconds_invalid[15] ______________________

raw = '15'

    @pytest.mark.parametrize(
        "raw",
        [
            "",
            "1s2m",
            "2m1m",
            "1h1h",
            "2m1h",
            "3s1h",
            "15",
            "0",
            "1h2",
            "-3s",
            "+3s",
            "1h-2m",
            " 2m",
            "2m ",
            "1h 2m",
            "2m\n",
            "1H",
            "2M",
            "3S",
            "٣s",
            "h",
            "m",
            "s",
            "1.5h",
            "1_0s",
        ],
    )
    def test_duration_seconds_invalid(raw):
>       param_type = click.DurationSeconds()

tasks\retry-delay\tests\test_DurationSeconds.py:76: 
_ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _

name = 'DurationSeconds'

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
E       AttributeError: DurationSeconds

..\..\AppData\Local\Temp\click-val-retry-delay-w8isn8v8\click\src\click\__init__.py:144: AttributeError
______________________ test_duration_seconds_invalid[0] _______________________

raw = '0'

    @pytest.mark.parametrize(
        "raw",
        [
            "",
            "1s2m",
            "2m1m",
            "1h1h",
            "2m1h",
            "3s1h",
            "15",
            "0",
            "1h2",
            "-3s",
            "+3s",
            "1h-2m",
            " 2m",
            "2m ",
            "1h 2m",
            "2m\n",
            "1H",
            "2M",
            "3S",
            "٣s",
            "h",
            "m",
            "s",
            "1.5h",
            "1_0s",
        ],
    )
    def test_duration_seconds_invalid(raw):
>       param_type = click.DurationSeconds()

tasks\retry-delay\tests\test_DurationSeconds.py:76: 
_ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _

name = 'DurationSeconds'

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
E       AttributeError: DurationSeconds

..\..\AppData\Local\Temp\click-val-retry-delay-w8isn8v8\click\src\click\__init__.py:144: AttributeError
_____________________ test_duration_seconds_invalid[1h2] ______________________

raw = '1h2'

    @pytest.mark.parametrize(
        "raw",
        [
            "",
            "1s2m",
            "2m1m",
            "1h1h",
            "2m1h",
            "3s1h",
            "15",
            "0",
            "1h2",
            "-3s",
            "+3s",
            "1h-2m",
            " 2m",
            "2m ",
            "1h 2m",
            "2m\n",
            "1H",
            "2M",
            "3S",
            "٣s",
            "h",
            "m",
            "s",
            "1.5h",
            "1_0s",
        ],
    )
    def test_duration_seconds_invalid(raw):
>       param_type = click.DurationSeconds()

tasks\retry-delay\tests\test_DurationSeconds.py:76: 
_ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _

name = 'DurationSeconds'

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
E       AttributeError: DurationSeconds

..\..\AppData\Local\Temp\click-val-retry-delay-w8isn8v8\click\src\click\__init__.py:144: AttributeError
_____________________ test_duration_seconds_invalid[-3s] ______________________

raw = '-3s'

    @pytest.mark.parametrize(
        "raw",
        [
            "",
            "1s2m",
            "2m1m",
            "1h1h",
            "2m1h",
            "3s1h",
            "15",
            "0",
            "1h2",
            "-3s",
            "+3s",
            "1h-2m",
            " 2m",
            "2m ",
            "1h 2m",
            "2m\n",
            "1H",
            "2M",
            "3S",
            "٣s",
            "h",
            "m",
            "s",
            "1.5h",
            "1_0s",
        ],
    )
    def test_duration_seconds_invalid(raw):
>       param_type = click.DurationSeconds()

tasks\retry-delay\tests\test_DurationSeconds.py:76: 
_ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _

name = 'DurationSeconds'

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
E       AttributeError: DurationSeconds

..\..\AppData\Local\Temp\click-val-retry-delay-w8isn8v8\click\src\click\__init__.py:144: AttributeError
_____________________ test_duration_seconds_invalid[+3s] ______________________

raw = '+3s'

    @pytest.mark.parametrize(
        "raw",
        [
            "",
            "1s2m",
            "2m1m",
            "1h1h",
            "2m1h",
            "3s1h",
            "15",
            "0",
            "1h2",
            "-3s",
            "+3s",
            "1h-2m",
            " 2m",
            "2m ",
            "1h 2m",
            "2m\n",
            "1H",
            "2M",
            "3S",
            "٣s",
            "h",
            "m",
            "s",
            "1.5h",
            "1_0s",
        ],
    )
    def test_duration_seconds_invalid(raw):
>       param_type = click.DurationSeconds()

tasks\retry-delay\tests\test_DurationSeconds.py:76: 
_ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _

name = 'DurationSeconds'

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
E       AttributeError: DurationSeconds

..\..\AppData\Local\Temp\click-val-retry-delay-w8isn8v8\click\src\click\__init__.py:144: AttributeError
____________________ test_duration_seconds_invalid[1h-2m] _____________________

raw = '1h-2m'

    @pytest.mark.parametrize(
        "raw",
        [
            "",
            "1s2m",
            "2m1m",
            "1h1h",
            "2m1h",
            "3s1h",
            "15",
            "0",
            "1h2",
            "-3s",
            "+3s",
            "1h-2m",
            " 2m",
            "2m ",
            "1h 2m",
            "2m\n",
            "1H",
            "2M",
            "3S",
            "٣s",
            "h",
            "m",
            "s",
            "1.5h",
            "1_0s",
        ],
    )
    def test_duration_seconds_invalid(raw):
>       param_type = click.DurationSeconds()

tasks\retry-delay\tests\test_DurationSeconds.py:76: 
_ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _

name = 'DurationSeconds'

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
E       AttributeError: DurationSeconds

..\..\AppData\Local\Temp\click-val-retry-delay-w8isn8v8\click\src\click\__init__.py:144: AttributeError
_____________________ test_duration_seconds_invalid[ 2m] ______________________

raw = ' 2m'

    @pytest.mark.parametrize(
        "raw",
        [
            "",
            "1s2m",
            "2m1m",
            "1h1h",
            "2m1h",
            "3s1h",
            "15",
            "0",
            "1h2",
            "-3s",
            "+3s",
            "1h-2m",
            " 2m",
            "2m ",
            "1h 2m",
            "2m\n",
            "1H",
            "2M",
            "3S",
            "٣s",
            "h",
            "m",
            "s",
            "1.5h",
            "1_0s",
        ],
    )
    def test_duration_seconds_invalid(raw):
>       param_type = click.DurationSeconds()

tasks\retry-delay\tests\test_DurationSeconds.py:76: 
_ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _

name = 'DurationSeconds'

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
E       AttributeError: DurationSeconds

..\..\AppData\Local\Temp\click-val-retry-delay-w8isn8v8\click\src\click\__init__.py:144: AttributeError
_____________________ test_duration_seconds_invalid[2m ] ______________________

raw = '2m '

    @pytest.mark.parametrize(
        "raw",
        [
            "",
            "1s2m",
            "2m1m",
            "1h1h",
            "2m1h",
            "3s1h",
            "15",
            "0",
            "1h2",
            "-3s",
            "+3s",
            "1h-2m",
            " 2m",
            "2m ",
            "1h 2m",
            "2m\n",
            "1H",
            "2M",
            "3S",
            "٣s",
            "h",
            "m",
            "s",
            "1.5h",
            "1_0s",
        ],
    )
    def test_duration_seconds_invalid(raw):
>       param_type = click.DurationSeconds()

tasks\retry-delay\tests\test_DurationSeconds.py:76: 
_ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _

name = 'DurationSeconds'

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
E       AttributeError: DurationSeconds

..\..\AppData\Local\Temp\click-val-retry-delay-w8isn8v8\click\src\click\__init__.py:144: AttributeError
____________________ test_duration_seconds_invalid[1h 2m] _____________________

raw = '1h 2m'

    @pytest.mark.parametrize(
        "raw",
        [
            "",
            "1s2m",
            "2m1m",
            "1h1h",
            "2m1h",
            "3s1h",
            "15",
            "0",
            "1h2",
            "-3s",
            "+3s",
            "1h-2m",
            " 2m",
            "2m ",
            "1h 2m",
            "2m\n",
            "1H",
            "2M",
            "3S",
            "٣s",
            "h",
            "m",
            "s",
            "1.5h",
            "1_0s",
        ],
    )
    def test_duration_seconds_invalid(raw):
>       param_type = click.DurationSeconds()

tasks\retry-delay\tests\test_DurationSeconds.py:76: 
_ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _

name = 'DurationSeconds'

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
E       AttributeError: DurationSeconds

..\..\AppData\Local\Temp\click-val-retry-delay-w8isn8v8\click\src\click\__init__.py:144: AttributeError
_____________________ test_duration_seconds_invalid[2m\n] _____________________

raw = '2m\n'

    @pytest.mark.parametrize(
        "raw",
        [
            "",
            "1s2m",
            "2m1m",
            "1h1h",
            "2m1h",
            "3s1h",
            "15",
            "0",
            "1h2",
            "-3s",
            "+3s",
            "1h-2m",
            " 2m",
            "2m ",
            "1h 2m",
            "2m\n",
            "1H",
            "2M",
            "3S",
            "٣s",
            "h",
            "m",
            "s",
            "1.5h",
            "1_0s",
        ],
    )
    def test_duration_seconds_invalid(raw):
>       param_type = click.DurationSeconds()

tasks\retry-delay\tests\test_DurationSeconds.py:76: 
_ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _

name = 'DurationSeconds'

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
E       AttributeError: DurationSeconds

..\..\AppData\Local\Temp\click-val-retry-delay-w8isn8v8\click\src\click\__init__.py:144: AttributeError
______________________ test_duration_seconds_invalid[1H] ______________________

raw = '1H'

    @pytest.mark.parametrize(
        "raw",
        [
            "",
            "1s2m",
            "2m1m",
            "1h1h",
            "2m1h",
            "3s1h",
            "15",
            "0",
            "1h2",
            "-3s",
            "+3s",
            "1h-2m",
            " 2m",
            "2m ",
            "1h 2m",
            "2m\n",
            "1H",
            "2M",
            "3S",
            "٣s",
            "h",
            "m",
            "s",
            "1.5h",
            "1_0s",
        ],
    )
    def test_duration_seconds_invalid(raw):
>       param_type = click.DurationSeconds()

tasks\retry-delay\tests\test_DurationSeconds.py:76: 
_ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _

name = 'DurationSeconds'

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
E       AttributeError: DurationSeconds

..\..\AppData\Local\Temp\click-val-retry-delay-w8isn8v8\click\src\click\__init__.py:144: AttributeError
______________________ test_duration_seconds_invalid[2M] ______________________

raw = '2M'

    @pytest.mark.parametrize(
        "raw",
        [
            "",
            "1s2m",
            "2m1m",
            "1h1h",
            "2m1h",
            "3s1h",
            "15",
            "0",
            "1h2",
            "-3s",
            "+3s",
            "1h-2m",
            " 2m",
            "2m ",
            "1h 2m",
            "2m\n",
            "1H",
            "2M",
            "3S",
            "٣s",
            "h",
            "m",
            "s",
            "1.5h",
            "1_0s",
        ],
    )
    def test_duration_seconds_invalid(raw):
>       param_type = click.DurationSeconds()

tasks\retry-delay\tests\test_DurationSeconds.py:76: 
_ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _

name = 'DurationSeconds'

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
E       AttributeError: DurationSeconds

..\..\AppData\Local\Temp\click-val-retry-delay-w8isn8v8\click\src\click\__init__.py:144: AttributeError
______________________ test_duration_seconds_invalid[3S] ______________________

raw = '3S'

    @pytest.mark.parametrize(
        "raw",
        [
            "",
            "1s2m",
            "2m1m",
            "1h1h",
            "2m1h",
            "3s1h",
            "15",
            "0",
            "1h2",
            "-3s",
            "+3s",
            "1h-2m",
            " 2m",
            "2m ",
            "1h 2m",
            "2m\n",
            "1H",
            "2M",
            "3S",
            "٣s",
            "h",
            "m",
            "s",
            "1.5h",
            "1_0s",
        ],
    )
    def test_duration_seconds_invalid(raw):
>       param_type = click.DurationSeconds()

tasks\retry-delay\tests\test_DurationSeconds.py:76: 
_ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _

name = 'DurationSeconds'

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
E       AttributeError: DurationSeconds

..\..\AppData\Local\Temp\click-val-retry-delay-w8isn8v8\click\src\click\__init__.py:144: AttributeError
___________________ test_duration_seconds_invalid[\u0663s] ____________________

raw = '٣s'

    @pytest.mark.parametrize(
        "raw",
        [
            "",
            "1s2m",
            "2m1m",
            "1h1h",
            "2m1h",
            "3s1h",
            "15",
            "0",
            "1h2",
            "-3s",
            "+3s",
            "1h-2m",
            " 2m",
            "2m ",
            "1h 2m",
            "2m\n",
            "1H",
            "2M",
            "3S",
            "٣s",
            "h",
            "m",
            "s",
            "1.5h",
            "1_0s",
        ],
    )
    def test_duration_seconds_invalid(raw):
>       param_type = click.DurationSeconds()

tasks\retry-delay\tests\test_DurationSeconds.py:76: 
_ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _

name = 'DurationSeconds'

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
E       AttributeError: DurationSeconds

..\..\AppData\Local\Temp\click-val-retry-delay-w8isn8v8\click\src\click\__init__.py:144: AttributeError
______________________ test_duration_seconds_invalid[h] _______________________

raw = 'h'

    @pytest.mark.parametrize(
        "raw",
        [
            "",
            "1s2m",
            "2m1m",
            "1h1h",
            "2m1h",
            "3s1h",
            "15",
            "0",
            "1h2",
            "-3s",
            "+3s",
            "1h-2m",
            " 2m",
            "2m ",
            "1h 2m",
            "2m\n",
            "1H",
            "2M",
            "3S",
            "٣s",
            "h",
            "m",
            "s",
            "1.5h",
            "1_0s",
        ],
    )
    def test_duration_seconds_invalid(raw):
>       param_type = click.DurationSeconds()

tasks\retry-delay\tests\test_DurationSeconds.py:76: 
_ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _

name = 'DurationSeconds'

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
E       AttributeError: DurationSeconds

..\..\AppData\Local\Temp\click-val-retry-delay-w8isn8v8\click\src\click\__init__.py:144: AttributeError
______________________ test_duration_seconds_invalid[m] _______________________

raw = 'm'

    @pytest.mark.parametrize(
        "raw",
        [
            "",
            "1s2m",
            "2m1m",
            "1h1h",
            "2m1h",
            "3s1h",
            "15",
            "0",
            "1h2",
            "-3s",
            "+3s",
            "1h-2m",
            " 2m",
            "2m ",
            "1h 2m",
            "2m\n",
            "1H",
            "2M",
            "3S",
            "٣s",
            "h",
            "m",
            "s",
            "1.5h",
            "1_0s",
        ],
    )
    def test_duration_seconds_invalid(raw):
>       param_type = click.DurationSeconds()

tasks\retry-delay\tests\test_DurationSeconds.py:76: 
_ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _

name = 'DurationSeconds'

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
E       AttributeError: DurationSeconds

..\..\AppData\Local\Temp\click-val-retry-delay-w8isn8v8\click\src\click\__init__.py:144: AttributeError
______________________ test_duration_seconds_invalid[s] _______________________

raw = 's'

    @pytest.mark.parametrize(
        "raw",
        [
            "",
            "1s2m",
            "2m1m",
            "1h1h",
            "2m1h",
            "3s1h",
            "15",
            "0",
            "1h2",
            "-3s",
            "+3s",
            "1h-2m",
            " 2m",
            "2m ",
            "1h 2m",
            "2m\n",
            "1H",
            "2M",
            "3S",
            "٣s",
            "h",
            "m",
            "s",
            "1.5h",
            "1_0s",
        ],
    )
    def test_duration_seconds_invalid(raw):
>       param_type = click.DurationSeconds()

tasks\retry-delay\tests\test_DurationSeconds.py:76: 
_ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _

name = 'DurationSeconds'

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
E       AttributeError: DurationSeconds

..\..\AppData\Local\Temp\click-val-retry-delay-w8isn8v8\click\src\click\__init__.py:144: AttributeError
_____________________ test_duration_seconds_invalid[1.5h] _____________________

raw = '1.5h'

    @pytest.mark.parametrize(
        "raw",
        [
            "",
            "1s2m",
            "2m1m",
            "1h1h",
            "2m1h",
            "3s1h",
            "15",
            "0",
            "1h2",
            "-3s",
            "+3s",
            "1h-2m",
            " 2m",
            "2m ",
            "1h 2m",
            "2m\n",
            "1H",
            "2M",
            "3S",
            "٣s",
            "h",
            "m",
            "s",
            "1.5h",
            "1_0s",
        ],
    )
    def test_duration_seconds_invalid(raw):
>       param_type = click.DurationSeconds()

tasks\retry-delay\tests\test_DurationSeconds.py:76: 
_ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _

name = 'DurationSeconds'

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
E       AttributeError: DurationSeconds

..\..\AppData\Local\Temp\click-val-retry-delay-w8isn8v8\click\src\click\__init__.py:144: AttributeError
_____________________ test_duration_seconds_invalid[1_0s] _____________________

raw = '1_0s'

    @pytest.mark.parametrize(
        "raw",
        [
            "",
            "1s2m",
            "2m1m",
            "1h1h",
            "2m1h",
            "3s1h",
            "15",
            "0",
            "1h2",
            "-3s",
            "+3s",
            "1h-2m",
            " 2m",
            "2m ",
            "1h 2m",
            "2m\n",
            "1H",
            "2M",
            "3S",
            "٣s",
            "h",
            "m",
            "s",
            "1.5h",
            "1_0s",
        ],
    )
    def test_duration_seconds_invalid(raw):
>       param_type = click.DurationSeconds()

tasks\retry-delay\tests\test_DurationSeconds.py:76: 
_ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _

name = 'DurationSeconds'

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
E       AttributeError: DurationSeconds

..\..\AppData\Local\Temp\click-val-retry-delay-w8isn8v8\click\src\click\__init__.py:144: AttributeError
__________________________ test_duration_seconds_cli __________________________

runner = <click.testing.CliRunner object at 0x00000193BDE7E5D0>

    def test_duration_seconds_cli(runner):
        seen = []
    
        @click.command()
>       @click.option("--delay", type=click.DurationSeconds())

tasks\retry-delay\tests\test_DurationSeconds.py:85: 
_ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _

name = 'DurationSeconds'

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
E       AttributeError: DurationSeconds

..\..\AppData\Local\Temp\click-val-retry-delay-w8isn8v8\click\src\click\__init__.py:144: AttributeError
=========================== short test summary info ===========================
FAILED tasks/retry-delay/tests/test_DurationSeconds.py::test_duration_seconds_valid[1h2m3s-3723]
FAILED tasks/retry-delay/tests/test_DurationSeconds.py::test_duration_seconds_valid[02m-120]
FAILED tasks/retry-delay/tests/test_DurationSeconds.py::test_duration_seconds_valid[1h5s-3605]
FAILED tasks/retry-delay/tests/test_DurationSeconds.py::test_duration_seconds_valid[0s-0]
FAILED tasks/retry-delay/tests/test_DurationSeconds.py::test_duration_seconds_valid[90m-5400]
FAILED tasks/retry-delay/tests/test_DurationSeconds.py::test_duration_seconds_valid[0h-0]
FAILED tasks/retry-delay/tests/test_DurationSeconds.py::test_duration_seconds_valid[00m-0]
FAILED tasks/retry-delay/tests/test_DurationSeconds.py::test_duration_seconds_valid[1h-3600]
FAILED tasks/retry-delay/tests/test_DurationSeconds.py::test_duration_seconds_valid[1h2m-3720]
FAILED tasks/retry-delay/tests/test_DurationSeconds.py::test_duration_seconds_valid[2m3s-123]
FAILED tasks/retry-delay/tests/test_DurationSeconds.py::test_duration_seconds_valid[120s-120]
FAILED tasks/retry-delay/tests/test_DurationSeconds.py::test_duration_seconds_valid[00h00m00s-0]
FAILED tasks/retry-delay/tests/test_DurationSeconds.py::test_duration_seconds_valid[1h90m100s-9100]
FAILED tasks/retry-delay/tests/test_DurationSeconds.py::test_duration_seconds_none
FAILED tasks/retry-delay/tests/test_DurationSeconds.py::test_duration_seconds_invalid[]
FAILED tasks/retry-delay/tests/test_DurationSeconds.py::test_duration_seconds_invalid[1s2m]
FAILED tasks/retry-delay/tests/test_DurationSeconds.py::test_duration_seconds_invalid[2m1m]
FAILED tasks/retry-delay/tests/test_DurationSeconds.py::test_duration_seconds_invalid[1h1h]
FAILED tasks/retry-delay/tests/test_DurationSeconds.py::test_duration_seconds_invalid[2m1h]
FAILED tasks/retry-delay/tests/test_DurationSeconds.py::test_duration_seconds_invalid[3s1h]
FAILED tasks/retry-delay/tests/test_DurationSeconds.py::test_duration_seconds_invalid[15]
FAILED tasks/retry-delay/tests/test_DurationSeconds.py::test_duration_seconds_invalid[0]
FAILED tasks/retry-delay/tests/test_DurationSeconds.py::test_duration_seconds_invalid[1h2]
FAILED tasks/retry-delay/tests/test_DurationSeconds.py::test_duration_seconds_invalid[-3s]
FAILED tasks/retry-delay/tests/test_DurationSeconds.py::test_duration_seconds_invalid[+3s]
FAILED tasks/retry-delay/tests/test_DurationSeconds.py::test_duration_seconds_invalid[1h-2m]
FAILED tasks/retry-delay/tests/test_DurationSeconds.py::test_duration_seconds_invalid[ 2m]
FAILED tasks/retry-delay/tests/test_DurationSeconds.py::test_duration_seconds_invalid[2m ]
FAILED tasks/retry-delay/tests/test_DurationSeconds.py::test_duration_seconds_invalid[1h 2m]
FAILED tasks/retry-delay/tests/test_DurationSeconds.py::test_duration_seconds_invalid[2m\n]
FAILED tasks/retry-delay/tests/test_DurationSeconds.py::test_duration_seconds_invalid[1H]
FAILED tasks/retry-delay/tests/test_DurationSeconds.py::test_duration_seconds_invalid[2M]
FAILED tasks/retry-delay/tests/test_DurationSeconds.py::test_duration_seconds_invalid[3S]
FAILED tasks/retry-delay/tests/test_DurationSeconds.py::test_duration_seconds_invalid[\u0663s]
FAILED tasks/retry-delay/tests/test_DurationSeconds.py::test_duration_seconds_invalid[h]
FAILED tasks/retry-delay/tests/test_DurationSeconds.py::test_duration_seconds_invalid[m]
FAILED tasks/retry-delay/tests/test_DurationSeconds.py::test_duration_seconds_invalid[s]
FAILED tasks/retry-delay/tests/test_DurationSeconds.py::test_duration_seconds_invalid[1.5h]
FAILED tasks/retry-delay/tests/test_DurationSeconds.py::test_duration_seconds_invalid[1_0s]
FAILED tasks/retry-delay/tests/test_DurationSeconds.py::test_duration_seconds_cli
40 failed in 1.12s
```

### 2. Post-patch Feature Tests
Command: `PYTHONPATH=<click>/src python -m pytest -p no:asyncio -q tasks/retry-delay/tests`
```text
........................................                                 [100%]
40 passed in 0.09s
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
........................................................................ [ 22%]
........................................................................ [ 25%]
........................................................................ [ 28%]
........................................................................ [ 31%]
........................................................................ [ 34%]
........................................................................ [ 37%]
........................................................................ [ 40%]
........................................................................ [ 43%]
........................................................................ [ 45%]
........................................................................ [ 48%]
........................................................................ [ 51%]
........................................................................ [ 54%]
........................................................................ [ 57%]
........................................................................ [ 60%]
..............................ss..........................ssss.......... [ 63%]
......................ssssssssssss......................ssssss.......... [ 66%]
........................................................................ [ 68%]
........................................................................ [ 71%]
.........ssss.ssssss.................................................... [ 74%]
..........................s.s........................................... [ 77%]
........ssssssssssssssssssssssssssssssssssssssssssssssssssssssssssssss.. [ 80%]
.........................................sssss...sssss.................. [ 83%]
........................................................................ [ 86%]
........................................................................ [ 88%]
........................................................................ [ 91%]
........................................................................ [ 94%]
........................................................................ [ 97%]
............................................................             [100%]
2399 passed, 108 skipped, 31000 deselected, 1 xfailed in 9.76s
```
