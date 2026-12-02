# Validation Report: `report-columns` (`click.ColumnProjection`)

- **Generated (UTC):** 2026-12-02T08:46:45Z
- **Click Version / Commit:** `8.5.1` (`cf19179e8e2fd54c601378cec9e0d21bb12b6fb1`)
- **Solution Patch Present:** `False`
- **Overall Status:** **BASELINE_VERIFIED_AWAITING_PATCH**

## Check Summary

| Check | Status | Exit Code | Summary |
| --- | --- | --- | --- |
| Pre-patch feature tests | `FAIL_AS_EXPECTED` | `1` | 21 failed in 0.79s |
| Post-patch feature tests | `PENDING` | `None` | Awaiting Teammate 1 solution.patch |
| Click regression suite | `PENDING` | `None` | Awaiting Teammate 1 solution.patch |

## Recorded Outputs

### 1. Pre-patch Feature Tests (Baseline)
Command: `PYTHONPATH=<click>/src python -m pytest -p no:asyncio -q tasks/report-columns/tests`
```text
FFFFFFFFFFFFFFFFFFFFF                                                    [100%]
================================== FAILURES ===================================
___________ test_column_projection_valid[id,name,-id,id-expected0] ____________

raw = 'id,name,-id,id', expected = ['name', 'id']

    @pytest.mark.parametrize(
        ("raw", "expected"),
        [
            ("id,name,-id,id", ["name", "id"]),
            ("id,id", ["id"]),
            ("-x", []),
            ("a1,-a1", []),
            ("-x,first_col", ["first_col"]),
            ("a,b,c,-b", ["a", "c"]),
        ],
    )
    def test_column_projection_valid(raw, expected):
>       param_type = click.ColumnProjection()

tasks\report-columns\tests\test_ColumnProjection.py:24: 
_ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _

name = 'ColumnProjection'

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
E       AttributeError: ColumnProjection

..\..\AppData\Local\Temp\click-val-report-columns-5jyt7gki\click\src\click\__init__.py:144: AttributeError
________________ test_column_projection_valid[id,id-expected1] ________________

raw = 'id,id', expected = ['id']

    @pytest.mark.parametrize(
        ("raw", "expected"),
        [
            ("id,name,-id,id", ["name", "id"]),
            ("id,id", ["id"]),
            ("-x", []),
            ("a1,-a1", []),
            ("-x,first_col", ["first_col"]),
            ("a,b,c,-b", ["a", "c"]),
        ],
    )
    def test_column_projection_valid(raw, expected):
>       param_type = click.ColumnProjection()

tasks\report-columns\tests\test_ColumnProjection.py:24: 
_ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _

name = 'ColumnProjection'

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
E       AttributeError: ColumnProjection

..\..\AppData\Local\Temp\click-val-report-columns-5jyt7gki\click\src\click\__init__.py:144: AttributeError
_________________ test_column_projection_valid[-x-expected2] __________________

raw = '-x', expected = []

    @pytest.mark.parametrize(
        ("raw", "expected"),
        [
            ("id,name,-id,id", ["name", "id"]),
            ("id,id", ["id"]),
            ("-x", []),
            ("a1,-a1", []),
            ("-x,first_col", ["first_col"]),
            ("a,b,c,-b", ["a", "c"]),
        ],
    )
    def test_column_projection_valid(raw, expected):
>       param_type = click.ColumnProjection()

tasks\report-columns\tests\test_ColumnProjection.py:24: 
_ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _

name = 'ColumnProjection'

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
E       AttributeError: ColumnProjection

..\..\AppData\Local\Temp\click-val-report-columns-5jyt7gki\click\src\click\__init__.py:144: AttributeError
_______________ test_column_projection_valid[a1,-a1-expected3] ________________

raw = 'a1,-a1', expected = []

    @pytest.mark.parametrize(
        ("raw", "expected"),
        [
            ("id,name,-id,id", ["name", "id"]),
            ("id,id", ["id"]),
            ("-x", []),
            ("a1,-a1", []),
            ("-x,first_col", ["first_col"]),
            ("a,b,c,-b", ["a", "c"]),
        ],
    )
    def test_column_projection_valid(raw, expected):
>       param_type = click.ColumnProjection()

tasks\report-columns\tests\test_ColumnProjection.py:24: 
_ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _

name = 'ColumnProjection'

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
E       AttributeError: ColumnProjection

..\..\AppData\Local\Temp\click-val-report-columns-5jyt7gki\click\src\click\__init__.py:144: AttributeError
____________ test_column_projection_valid[-x,first_col-expected4] _____________

raw = '-x,first_col', expected = ['first_col']

    @pytest.mark.parametrize(
        ("raw", "expected"),
        [
            ("id,name,-id,id", ["name", "id"]),
            ("id,id", ["id"]),
            ("-x", []),
            ("a1,-a1", []),
            ("-x,first_col", ["first_col"]),
            ("a,b,c,-b", ["a", "c"]),
        ],
    )
    def test_column_projection_valid(raw, expected):
>       param_type = click.ColumnProjection()

tasks\report-columns\tests\test_ColumnProjection.py:24: 
_ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _

name = 'ColumnProjection'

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
E       AttributeError: ColumnProjection

..\..\AppData\Local\Temp\click-val-report-columns-5jyt7gki\click\src\click\__init__.py:144: AttributeError
______________ test_column_projection_valid[a,b,c,-b-expected5] _______________

raw = 'a,b,c,-b', expected = ['a', 'c']

    @pytest.mark.parametrize(
        ("raw", "expected"),
        [
            ("id,name,-id,id", ["name", "id"]),
            ("id,id", ["id"]),
            ("-x", []),
            ("a1,-a1", []),
            ("-x,first_col", ["first_col"]),
            ("a,b,c,-b", ["a", "c"]),
        ],
    )
    def test_column_projection_valid(raw, expected):
>       param_type = click.ColumnProjection()

tasks\report-columns\tests\test_ColumnProjection.py:24: 
_ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _

name = 'ColumnProjection'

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
E       AttributeError: ColumnProjection

..\..\AppData\Local\Temp\click-val-report-columns-5jyt7gki\click\src\click\__init__.py:144: AttributeError
_________________________ test_column_projection_none _________________________

    def test_column_projection_none():
>       param_type = click.ColumnProjection()

tasks\report-columns\tests\test_ColumnProjection.py:35: 
_ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _

name = 'ColumnProjection'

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
E       AttributeError: ColumnProjection

..\..\AppData\Local\Temp\click-val-report-columns-5jyt7gki\click\src\click\__init__.py:144: AttributeError
______________________ test_column_projection_invalid[] _______________________

raw = ''

    @pytest.mark.parametrize(
        "raw",
        [
            "",
            "a,",
            ",a",
            "a,,b",
            "A",
            "-",
            "a, b",
            " a",
            "a ",
            "0x",
            "--x",
            "-A",
            "_col",
        ],
    )
    def test_column_projection_invalid(raw):
>       param_type = click.ColumnProjection()

tasks\report-columns\tests\test_ColumnProjection.py:58: 
_ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _

name = 'ColumnProjection'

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
E       AttributeError: ColumnProjection

..\..\AppData\Local\Temp\click-val-report-columns-5jyt7gki\click\src\click\__init__.py:144: AttributeError
_____________________ test_column_projection_invalid[a,] ______________________

raw = 'a,'

    @pytest.mark.parametrize(
        "raw",
        [
            "",
            "a,",
            ",a",
            "a,,b",
            "A",
            "-",
            "a, b",
            " a",
            "a ",
            "0x",
            "--x",
            "-A",
            "_col",
        ],
    )
    def test_column_projection_invalid(raw):
>       param_type = click.ColumnProjection()

tasks\report-columns\tests\test_ColumnProjection.py:58: 
_ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _

name = 'ColumnProjection'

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
E       AttributeError: ColumnProjection

..\..\AppData\Local\Temp\click-val-report-columns-5jyt7gki\click\src\click\__init__.py:144: AttributeError
_____________________ test_column_projection_invalid[,a] ______________________

raw = ',a'

    @pytest.mark.parametrize(
        "raw",
        [
            "",
            "a,",
            ",a",
            "a,,b",
            "A",
            "-",
            "a, b",
            " a",
            "a ",
            "0x",
            "--x",
            "-A",
            "_col",
        ],
    )
    def test_column_projection_invalid(raw):
>       param_type = click.ColumnProjection()

tasks\report-columns\tests\test_ColumnProjection.py:58: 
_ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _

name = 'ColumnProjection'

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
E       AttributeError: ColumnProjection

..\..\AppData\Local\Temp\click-val-report-columns-5jyt7gki\click\src\click\__init__.py:144: AttributeError
____________________ test_column_projection_invalid[a,,b] _____________________

raw = 'a,,b'

    @pytest.mark.parametrize(
        "raw",
        [
            "",
            "a,",
            ",a",
            "a,,b",
            "A",
            "-",
            "a, b",
            " a",
            "a ",
            "0x",
            "--x",
            "-A",
            "_col",
        ],
    )
    def test_column_projection_invalid(raw):
>       param_type = click.ColumnProjection()

tasks\report-columns\tests\test_ColumnProjection.py:58: 
_ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _

name = 'ColumnProjection'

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
E       AttributeError: ColumnProjection

..\..\AppData\Local\Temp\click-val-report-columns-5jyt7gki\click\src\click\__init__.py:144: AttributeError
______________________ test_column_projection_invalid[A] ______________________

raw = 'A'

    @pytest.mark.parametrize(
        "raw",
        [
            "",
            "a,",
            ",a",
            "a,,b",
            "A",
            "-",
            "a, b",
            " a",
            "a ",
            "0x",
            "--x",
            "-A",
            "_col",
        ],
    )
    def test_column_projection_invalid(raw):
>       param_type = click.ColumnProjection()

tasks\report-columns\tests\test_ColumnProjection.py:58: 
_ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _

name = 'ColumnProjection'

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
E       AttributeError: ColumnProjection

..\..\AppData\Local\Temp\click-val-report-columns-5jyt7gki\click\src\click\__init__.py:144: AttributeError
______________________ test_column_projection_invalid[-] ______________________

raw = '-'

    @pytest.mark.parametrize(
        "raw",
        [
            "",
            "a,",
            ",a",
            "a,,b",
            "A",
            "-",
            "a, b",
            " a",
            "a ",
            "0x",
            "--x",
            "-A",
            "_col",
        ],
    )
    def test_column_projection_invalid(raw):
>       param_type = click.ColumnProjection()

tasks\report-columns\tests\test_ColumnProjection.py:58: 
_ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _

name = 'ColumnProjection'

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
E       AttributeError: ColumnProjection

..\..\AppData\Local\Temp\click-val-report-columns-5jyt7gki\click\src\click\__init__.py:144: AttributeError
____________________ test_column_projection_invalid[a, b] _____________________

raw = 'a, b'

    @pytest.mark.parametrize(
        "raw",
        [
            "",
            "a,",
            ",a",
            "a,,b",
            "A",
            "-",
            "a, b",
            " a",
            "a ",
            "0x",
            "--x",
            "-A",
            "_col",
        ],
    )
    def test_column_projection_invalid(raw):
>       param_type = click.ColumnProjection()

tasks\report-columns\tests\test_ColumnProjection.py:58: 
_ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _

name = 'ColumnProjection'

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
E       AttributeError: ColumnProjection

..\..\AppData\Local\Temp\click-val-report-columns-5jyt7gki\click\src\click\__init__.py:144: AttributeError
_____________________ test_column_projection_invalid[ a] ______________________

raw = ' a'

    @pytest.mark.parametrize(
        "raw",
        [
            "",
            "a,",
            ",a",
            "a,,b",
            "A",
            "-",
            "a, b",
            " a",
            "a ",
            "0x",
            "--x",
            "-A",
            "_col",
        ],
    )
    def test_column_projection_invalid(raw):
>       param_type = click.ColumnProjection()

tasks\report-columns\tests\test_ColumnProjection.py:58: 
_ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _

name = 'ColumnProjection'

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
E       AttributeError: ColumnProjection

..\..\AppData\Local\Temp\click-val-report-columns-5jyt7gki\click\src\click\__init__.py:144: AttributeError
_____________________ test_column_projection_invalid[a ] ______________________

raw = 'a '

    @pytest.mark.parametrize(
        "raw",
        [
            "",
            "a,",
            ",a",
            "a,,b",
            "A",
            "-",
            "a, b",
            " a",
            "a ",
            "0x",
            "--x",
            "-A",
            "_col",
        ],
    )
    def test_column_projection_invalid(raw):
>       param_type = click.ColumnProjection()

tasks\report-columns\tests\test_ColumnProjection.py:58: 
_ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _

name = 'ColumnProjection'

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
E       AttributeError: ColumnProjection

..\..\AppData\Local\Temp\click-val-report-columns-5jyt7gki\click\src\click\__init__.py:144: AttributeError
_____________________ test_column_projection_invalid[0x] ______________________

raw = '0x'

    @pytest.mark.parametrize(
        "raw",
        [
            "",
            "a,",
            ",a",
            "a,,b",
            "A",
            "-",
            "a, b",
            " a",
            "a ",
            "0x",
            "--x",
            "-A",
            "_col",
        ],
    )
    def test_column_projection_invalid(raw):
>       param_type = click.ColumnProjection()

tasks\report-columns\tests\test_ColumnProjection.py:58: 
_ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _

name = 'ColumnProjection'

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
E       AttributeError: ColumnProjection

..\..\AppData\Local\Temp\click-val-report-columns-5jyt7gki\click\src\click\__init__.py:144: AttributeError
_____________________ test_column_projection_invalid[--x] _____________________

raw = '--x'

    @pytest.mark.parametrize(
        "raw",
        [
            "",
            "a,",
            ",a",
            "a,,b",
            "A",
            "-",
            "a, b",
            " a",
            "a ",
            "0x",
            "--x",
            "-A",
            "_col",
        ],
    )
    def test_column_projection_invalid(raw):
>       param_type = click.ColumnProjection()

tasks\report-columns\tests\test_ColumnProjection.py:58: 
_ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _

name = 'ColumnProjection'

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
E       AttributeError: ColumnProjection

..\..\AppData\Local\Temp\click-val-report-columns-5jyt7gki\click\src\click\__init__.py:144: AttributeError
_____________________ test_column_projection_invalid[-A] ______________________

raw = '-A'

    @pytest.mark.parametrize(
        "raw",
        [
            "",
            "a,",
            ",a",
            "a,,b",
            "A",
            "-",
            "a, b",
            " a",
            "a ",
            "0x",
            "--x",
            "-A",
            "_col",
        ],
    )
    def test_column_projection_invalid(raw):
>       param_type = click.ColumnProjection()

tasks\report-columns\tests\test_ColumnProjection.py:58: 
_ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _

name = 'ColumnProjection'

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
E       AttributeError: ColumnProjection

..\..\AppData\Local\Temp\click-val-report-columns-5jyt7gki\click\src\click\__init__.py:144: AttributeError
____________________ test_column_projection_invalid[_col] _____________________

raw = '_col'

    @pytest.mark.parametrize(
        "raw",
        [
            "",
            "a,",
            ",a",
            "a,,b",
            "A",
            "-",
            "a, b",
            " a",
            "a ",
            "0x",
            "--x",
            "-A",
            "_col",
        ],
    )
    def test_column_projection_invalid(raw):
>       param_type = click.ColumnProjection()

tasks\report-columns\tests\test_ColumnProjection.py:58: 
_ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _

name = 'ColumnProjection'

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
E       AttributeError: ColumnProjection

..\..\AppData\Local\Temp\click-val-report-columns-5jyt7gki\click\src\click\__init__.py:144: AttributeError
_________________________ test_column_projection_cli __________________________

runner = <click.testing.CliRunner object at 0x000002BE5865E0F0>

    def test_column_projection_cli(runner):
        seen = []
    
        @click.command()
>       @click.option("--columns", type=click.ColumnProjection())

tasks\report-columns\tests\test_ColumnProjection.py:67: 
_ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _

name = 'ColumnProjection'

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
E       AttributeError: ColumnProjection

..\..\AppData\Local\Temp\click-val-report-columns-5jyt7gki\click\src\click\__init__.py:144: AttributeError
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
21 failed in 0.79s
```
