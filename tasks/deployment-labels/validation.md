# Validation Report: `deployment-labels` (`click.LabelMap`)

- **Generated (UTC):** 2026-12-02T08:46:45Z
- **Click Version / Commit:** `8.5.1` (`cf19179e8e2fd54c601378cec9e0d21bb12b6fb1`)
- **Solution Patch Present:** `False`
- **Overall Status:** **BASELINE_VERIFIED_AWAITING_PATCH**

## Check Summary

| Check | Status | Exit Code | Summary |
| --- | --- | --- | --- |
| Pre-patch feature tests | `FAIL_AS_EXPECTED` | `1` | 17 failed in 0.72s |
| Post-patch feature tests | `PENDING` | `None` | Awaiting Teammate 1 solution.patch |
| Click regression suite | `PENDING` | `None` | Awaiting Teammate 1 solution.patch |

## Recorded Outputs

### 1. Pre-patch Feature Tests (Baseline)
Command: `PYTHONPATH=<click>/src python -m pytest -p no:asyncio -q tasks/deployment-labels/tests`
```text
FFFFFFFFFFFFFFFFF                                                        [100%]
================================== FAILURES ===================================
__________________ test_label_map_valid[env=prod-expected0] ___________________

raw = 'env=prod', expected = {'env': 'prod'}

    @pytest.mark.parametrize(
        ("raw", "expected"),
        [
            ("env=prod", {"env": "prod"}),
            (" A = 1 , a=x=y", {"A": "1", "a": "x=y"}),
            ("_x2=hello world", {"_x2": "hello world"}),
            ("tier=web,region=us-east-1", {"tier": "web", "region": "us-east-1"}),
        ],
    )
    def test_label_map_valid(raw, expected):
>       param_type = click.LabelMap()

tasks\deployment-labels\tests\test_LabelMap.py:22: 
_ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _

name = 'LabelMap'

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
E       AttributeError: LabelMap

..\..\AppData\Local\Temp\click-val-deployment-labels-wxdttou_\click\src\click\__init__.py:144: AttributeError
_______________ test_label_map_valid[ A = 1 , a=x=y-expected1] ________________

raw = ' A = 1 , a=x=y', expected = {'A': '1', 'a': 'x=y'}

    @pytest.mark.parametrize(
        ("raw", "expected"),
        [
            ("env=prod", {"env": "prod"}),
            (" A = 1 , a=x=y", {"A": "1", "a": "x=y"}),
            ("_x2=hello world", {"_x2": "hello world"}),
            ("tier=web,region=us-east-1", {"tier": "web", "region": "us-east-1"}),
        ],
    )
    def test_label_map_valid(raw, expected):
>       param_type = click.LabelMap()

tasks\deployment-labels\tests\test_LabelMap.py:22: 
_ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _

name = 'LabelMap'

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
E       AttributeError: LabelMap

..\..\AppData\Local\Temp\click-val-deployment-labels-wxdttou_\click\src\click\__init__.py:144: AttributeError
_______________ test_label_map_valid[_x2=hello world-expected2] _______________

raw = '_x2=hello world', expected = {'_x2': 'hello world'}

    @pytest.mark.parametrize(
        ("raw", "expected"),
        [
            ("env=prod", {"env": "prod"}),
            (" A = 1 , a=x=y", {"A": "1", "a": "x=y"}),
            ("_x2=hello world", {"_x2": "hello world"}),
            ("tier=web,region=us-east-1", {"tier": "web", "region": "us-east-1"}),
        ],
    )
    def test_label_map_valid(raw, expected):
>       param_type = click.LabelMap()

tasks\deployment-labels\tests\test_LabelMap.py:22: 
_ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _

name = 'LabelMap'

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
E       AttributeError: LabelMap

..\..\AppData\Local\Temp\click-val-deployment-labels-wxdttou_\click\src\click\__init__.py:144: AttributeError
__________ test_label_map_valid[tier=web,region=us-east-1-expected3] __________

raw = 'tier=web,region=us-east-1'
expected = {'region': 'us-east-1', 'tier': 'web'}

    @pytest.mark.parametrize(
        ("raw", "expected"),
        [
            ("env=prod", {"env": "prod"}),
            (" A = 1 , a=x=y", {"A": "1", "a": "x=y"}),
            ("_x2=hello world", {"_x2": "hello world"}),
            ("tier=web,region=us-east-1", {"tier": "web", "region": "us-east-1"}),
        ],
    )
    def test_label_map_valid(raw, expected):
>       param_type = click.LabelMap()

tasks\deployment-labels\tests\test_LabelMap.py:22: 
_ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _

name = 'LabelMap'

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
E       AttributeError: LabelMap

..\..\AppData\Local\Temp\click-val-deployment-labels-wxdttou_\click\src\click\__init__.py:144: AttributeError
_____________________________ test_label_map_none _____________________________

    def test_label_map_none():
>       param_type = click.LabelMap()

tasks\deployment-labels\tests\test_LabelMap.py:32: 
_ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _

name = 'LabelMap'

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
E       AttributeError: LabelMap

..\..\AppData\Local\Temp\click-val-deployment-labels-wxdttou_\click\src\click\__init__.py:144: AttributeError
__________________________ test_label_map_invalid[] ___________________________

raw = ''

    @pytest.mark.parametrize(
        "raw",
        [
            "",
            "env",
            "a=1, a =2",
            "a= ",
            "a=",
            "=val",
            "7k=z",
            "a=x,",
            ",a=x",
            "ñ=x",
            "a-b=1",
        ],
    )
    def test_label_map_invalid(raw):
>       param_type = click.LabelMap()

tasks\deployment-labels\tests\test_LabelMap.py:53: 
_ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _

name = 'LabelMap'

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
E       AttributeError: LabelMap

..\..\AppData\Local\Temp\click-val-deployment-labels-wxdttou_\click\src\click\__init__.py:144: AttributeError
_________________________ test_label_map_invalid[env] _________________________

raw = 'env'

    @pytest.mark.parametrize(
        "raw",
        [
            "",
            "env",
            "a=1, a =2",
            "a= ",
            "a=",
            "=val",
            "7k=z",
            "a=x,",
            ",a=x",
            "ñ=x",
            "a-b=1",
        ],
    )
    def test_label_map_invalid(raw):
>       param_type = click.LabelMap()

tasks\deployment-labels\tests\test_LabelMap.py:53: 
_ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _

name = 'LabelMap'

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
E       AttributeError: LabelMap

..\..\AppData\Local\Temp\click-val-deployment-labels-wxdttou_\click\src\click\__init__.py:144: AttributeError
______________________ test_label_map_invalid[a=1, a =2] ______________________

raw = 'a=1, a =2'

    @pytest.mark.parametrize(
        "raw",
        [
            "",
            "env",
            "a=1, a =2",
            "a= ",
            "a=",
            "=val",
            "7k=z",
            "a=x,",
            ",a=x",
            "ñ=x",
            "a-b=1",
        ],
    )
    def test_label_map_invalid(raw):
>       param_type = click.LabelMap()

tasks\deployment-labels\tests\test_LabelMap.py:53: 
_ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _

name = 'LabelMap'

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
E       AttributeError: LabelMap

..\..\AppData\Local\Temp\click-val-deployment-labels-wxdttou_\click\src\click\__init__.py:144: AttributeError
_________________________ test_label_map_invalid[a= ] _________________________

raw = 'a= '

    @pytest.mark.parametrize(
        "raw",
        [
            "",
            "env",
            "a=1, a =2",
            "a= ",
            "a=",
            "=val",
            "7k=z",
            "a=x,",
            ",a=x",
            "ñ=x",
            "a-b=1",
        ],
    )
    def test_label_map_invalid(raw):
>       param_type = click.LabelMap()

tasks\deployment-labels\tests\test_LabelMap.py:53: 
_ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _

name = 'LabelMap'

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
E       AttributeError: LabelMap

..\..\AppData\Local\Temp\click-val-deployment-labels-wxdttou_\click\src\click\__init__.py:144: AttributeError
_________________________ test_label_map_invalid[a=] __________________________

raw = 'a='

    @pytest.mark.parametrize(
        "raw",
        [
            "",
            "env",
            "a=1, a =2",
            "a= ",
            "a=",
            "=val",
            "7k=z",
            "a=x,",
            ",a=x",
            "ñ=x",
            "a-b=1",
        ],
    )
    def test_label_map_invalid(raw):
>       param_type = click.LabelMap()

tasks\deployment-labels\tests\test_LabelMap.py:53: 
_ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _

name = 'LabelMap'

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
E       AttributeError: LabelMap

..\..\AppData\Local\Temp\click-val-deployment-labels-wxdttou_\click\src\click\__init__.py:144: AttributeError
________________________ test_label_map_invalid[=val] _________________________

raw = '=val'

    @pytest.mark.parametrize(
        "raw",
        [
            "",
            "env",
            "a=1, a =2",
            "a= ",
            "a=",
            "=val",
            "7k=z",
            "a=x,",
            ",a=x",
            "ñ=x",
            "a-b=1",
        ],
    )
    def test_label_map_invalid(raw):
>       param_type = click.LabelMap()

tasks\deployment-labels\tests\test_LabelMap.py:53: 
_ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _

name = 'LabelMap'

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
E       AttributeError: LabelMap

..\..\AppData\Local\Temp\click-val-deployment-labels-wxdttou_\click\src\click\__init__.py:144: AttributeError
________________________ test_label_map_invalid[7k=z] _________________________

raw = '7k=z'

    @pytest.mark.parametrize(
        "raw",
        [
            "",
            "env",
            "a=1, a =2",
            "a= ",
            "a=",
            "=val",
            "7k=z",
            "a=x,",
            ",a=x",
            "ñ=x",
            "a-b=1",
        ],
    )
    def test_label_map_invalid(raw):
>       param_type = click.LabelMap()

tasks\deployment-labels\tests\test_LabelMap.py:53: 
_ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _

name = 'LabelMap'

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
E       AttributeError: LabelMap

..\..\AppData\Local\Temp\click-val-deployment-labels-wxdttou_\click\src\click\__init__.py:144: AttributeError
________________________ test_label_map_invalid[a=x,] _________________________

raw = 'a=x,'

    @pytest.mark.parametrize(
        "raw",
        [
            "",
            "env",
            "a=1, a =2",
            "a= ",
            "a=",
            "=val",
            "7k=z",
            "a=x,",
            ",a=x",
            "ñ=x",
            "a-b=1",
        ],
    )
    def test_label_map_invalid(raw):
>       param_type = click.LabelMap()

tasks\deployment-labels\tests\test_LabelMap.py:53: 
_ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _

name = 'LabelMap'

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
E       AttributeError: LabelMap

..\..\AppData\Local\Temp\click-val-deployment-labels-wxdttou_\click\src\click\__init__.py:144: AttributeError
________________________ test_label_map_invalid[,a=x] _________________________

raw = ',a=x'

    @pytest.mark.parametrize(
        "raw",
        [
            "",
            "env",
            "a=1, a =2",
            "a= ",
            "a=",
            "=val",
            "7k=z",
            "a=x,",
            ",a=x",
            "ñ=x",
            "a-b=1",
        ],
    )
    def test_label_map_invalid(raw):
>       param_type = click.LabelMap()

tasks\deployment-labels\tests\test_LabelMap.py:53: 
_ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _

name = 'LabelMap'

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
E       AttributeError: LabelMap

..\..\AppData\Local\Temp\click-val-deployment-labels-wxdttou_\click\src\click\__init__.py:144: AttributeError
_______________________ test_label_map_invalid[\xf1=x] ________________________

raw = 'ñ=x'

    @pytest.mark.parametrize(
        "raw",
        [
            "",
            "env",
            "a=1, a =2",
            "a= ",
            "a=",
            "=val",
            "7k=z",
            "a=x,",
            ",a=x",
            "ñ=x",
            "a-b=1",
        ],
    )
    def test_label_map_invalid(raw):
>       param_type = click.LabelMap()

tasks\deployment-labels\tests\test_LabelMap.py:53: 
_ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _

name = 'LabelMap'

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
E       AttributeError: LabelMap

..\..\AppData\Local\Temp\click-val-deployment-labels-wxdttou_\click\src\click\__init__.py:144: AttributeError
________________________ test_label_map_invalid[a-b=1] ________________________

raw = 'a-b=1'

    @pytest.mark.parametrize(
        "raw",
        [
            "",
            "env",
            "a=1, a =2",
            "a= ",
            "a=",
            "=val",
            "7k=z",
            "a=x,",
            ",a=x",
            "ñ=x",
            "a-b=1",
        ],
    )
    def test_label_map_invalid(raw):
>       param_type = click.LabelMap()

tasks\deployment-labels\tests\test_LabelMap.py:53: 
_ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _

name = 'LabelMap'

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
E       AttributeError: LabelMap

..\..\AppData\Local\Temp\click-val-deployment-labels-wxdttou_\click\src\click\__init__.py:144: AttributeError
_____________________________ test_label_map_cli ______________________________

runner = <click.testing.CliRunner object at 0x000001D6BFD1E9C0>

    def test_label_map_cli(runner):
        seen = []
    
        @click.command()
>       @click.option("--labels", type=click.LabelMap())

tasks\deployment-labels\tests\test_LabelMap.py:62: 
_ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _

name = 'LabelMap'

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
E       AttributeError: LabelMap

..\..\AppData\Local\Temp\click-val-deployment-labels-wxdttou_\click\src\click\__init__.py:144: AttributeError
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
17 failed in 0.72s
```
