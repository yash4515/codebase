# Validation Report: `weekday-schedule` (`click.WeekdaySchedule`)

- **Generated (UTC):** 2026-12-02T08:46:45Z
- **Click Version / Commit:** `8.5.1` (`cf19179e8e2fd54c601378cec9e0d21bb12b6fb1`)
- **Solution Patch Present:** `False`
- **Overall Status:** **BASELINE_VERIFIED_AWAITING_PATCH**

## Check Summary

| Check | Status | Exit Code | Summary |
| --- | --- | --- | --- |
| Pre-patch feature tests | `FAIL_AS_EXPECTED` | `1` | 22 failed in 0.80s |
| Post-patch feature tests | `PENDING` | `None` | Awaiting Teammate 1 solution.patch |
| Click regression suite | `PENDING` | `None` | Awaiting Teammate 1 solution.patch |

## Recorded Outputs

### 1. Pre-patch Feature Tests (Baseline)
Command: `PYTHONPATH=<click>/src python -m pytest -p no:asyncio -q tasks/weekday-schedule/tests`
```text
FFFFFFFFFFFFFFFFFFFFFF                                                   [100%]
================================== FAILURES ===================================
_______________ test_weekday_schedule_valid[fri-mon-expected0] ________________

raw = 'fri-mon', expected = ['fri', 'sat', 'sun', 'mon']

    @pytest.mark.parametrize(
        ("raw", "expected"),
        [
            ("fri-mon", ["fri", "sat", "sun", "mon"]),
            ("mon-mon", ["mon"]),
            ("wed,mon-wed", ["wed", "mon", "tue"]),
            ("sun", ["sun"]),
            ("mon,tue,mon", ["mon", "tue"]),
            ("mon-sun", ["mon", "tue", "wed", "thu", "fri", "sat", "sun"]),
            ("sat-sun,fri", ["sat", "sun", "fri"]),
        ],
    )
    def test_weekday_schedule_valid(raw, expected):
>       param_type = click.WeekdaySchedule()

tasks\weekday-schedule\tests\test_WeekdaySchedule.py:25: 
_ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _

name = 'WeekdaySchedule'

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
E       AttributeError: WeekdaySchedule

..\..\AppData\Local\Temp\click-val-weekday-schedule-31digq19\click\src\click\__init__.py:144: AttributeError
_______________ test_weekday_schedule_valid[mon-mon-expected1] ________________

raw = 'mon-mon', expected = ['mon']

    @pytest.mark.parametrize(
        ("raw", "expected"),
        [
            ("fri-mon", ["fri", "sat", "sun", "mon"]),
            ("mon-mon", ["mon"]),
            ("wed,mon-wed", ["wed", "mon", "tue"]),
            ("sun", ["sun"]),
            ("mon,tue,mon", ["mon", "tue"]),
            ("mon-sun", ["mon", "tue", "wed", "thu", "fri", "sat", "sun"]),
            ("sat-sun,fri", ["sat", "sun", "fri"]),
        ],
    )
    def test_weekday_schedule_valid(raw, expected):
>       param_type = click.WeekdaySchedule()

tasks\weekday-schedule\tests\test_WeekdaySchedule.py:25: 
_ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _

name = 'WeekdaySchedule'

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
E       AttributeError: WeekdaySchedule

..\..\AppData\Local\Temp\click-val-weekday-schedule-31digq19\click\src\click\__init__.py:144: AttributeError
_____________ test_weekday_schedule_valid[wed,mon-wed-expected2] ______________

raw = 'wed,mon-wed', expected = ['wed', 'mon', 'tue']

    @pytest.mark.parametrize(
        ("raw", "expected"),
        [
            ("fri-mon", ["fri", "sat", "sun", "mon"]),
            ("mon-mon", ["mon"]),
            ("wed,mon-wed", ["wed", "mon", "tue"]),
            ("sun", ["sun"]),
            ("mon,tue,mon", ["mon", "tue"]),
            ("mon-sun", ["mon", "tue", "wed", "thu", "fri", "sat", "sun"]),
            ("sat-sun,fri", ["sat", "sun", "fri"]),
        ],
    )
    def test_weekday_schedule_valid(raw, expected):
>       param_type = click.WeekdaySchedule()

tasks\weekday-schedule\tests\test_WeekdaySchedule.py:25: 
_ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _

name = 'WeekdaySchedule'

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
E       AttributeError: WeekdaySchedule

..\..\AppData\Local\Temp\click-val-weekday-schedule-31digq19\click\src\click\__init__.py:144: AttributeError
_________________ test_weekday_schedule_valid[sun-expected3] __________________

raw = 'sun', expected = ['sun']

    @pytest.mark.parametrize(
        ("raw", "expected"),
        [
            ("fri-mon", ["fri", "sat", "sun", "mon"]),
            ("mon-mon", ["mon"]),
            ("wed,mon-wed", ["wed", "mon", "tue"]),
            ("sun", ["sun"]),
            ("mon,tue,mon", ["mon", "tue"]),
            ("mon-sun", ["mon", "tue", "wed", "thu", "fri", "sat", "sun"]),
            ("sat-sun,fri", ["sat", "sun", "fri"]),
        ],
    )
    def test_weekday_schedule_valid(raw, expected):
>       param_type = click.WeekdaySchedule()

tasks\weekday-schedule\tests\test_WeekdaySchedule.py:25: 
_ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _

name = 'WeekdaySchedule'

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
E       AttributeError: WeekdaySchedule

..\..\AppData\Local\Temp\click-val-weekday-schedule-31digq19\click\src\click\__init__.py:144: AttributeError
_____________ test_weekday_schedule_valid[mon,tue,mon-expected4] ______________

raw = 'mon,tue,mon', expected = ['mon', 'tue']

    @pytest.mark.parametrize(
        ("raw", "expected"),
        [
            ("fri-mon", ["fri", "sat", "sun", "mon"]),
            ("mon-mon", ["mon"]),
            ("wed,mon-wed", ["wed", "mon", "tue"]),
            ("sun", ["sun"]),
            ("mon,tue,mon", ["mon", "tue"]),
            ("mon-sun", ["mon", "tue", "wed", "thu", "fri", "sat", "sun"]),
            ("sat-sun,fri", ["sat", "sun", "fri"]),
        ],
    )
    def test_weekday_schedule_valid(raw, expected):
>       param_type = click.WeekdaySchedule()

tasks\weekday-schedule\tests\test_WeekdaySchedule.py:25: 
_ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _

name = 'WeekdaySchedule'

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
E       AttributeError: WeekdaySchedule

..\..\AppData\Local\Temp\click-val-weekday-schedule-31digq19\click\src\click\__init__.py:144: AttributeError
_______________ test_weekday_schedule_valid[mon-sun-expected5] ________________

raw = 'mon-sun', expected = ['mon', 'tue', 'wed', 'thu', 'fri', 'sat', ...]

    @pytest.mark.parametrize(
        ("raw", "expected"),
        [
            ("fri-mon", ["fri", "sat", "sun", "mon"]),
            ("mon-mon", ["mon"]),
            ("wed,mon-wed", ["wed", "mon", "tue"]),
            ("sun", ["sun"]),
            ("mon,tue,mon", ["mon", "tue"]),
            ("mon-sun", ["mon", "tue", "wed", "thu", "fri", "sat", "sun"]),
            ("sat-sun,fri", ["sat", "sun", "fri"]),
        ],
    )
    def test_weekday_schedule_valid(raw, expected):
>       param_type = click.WeekdaySchedule()

tasks\weekday-schedule\tests\test_WeekdaySchedule.py:25: 
_ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _

name = 'WeekdaySchedule'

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
E       AttributeError: WeekdaySchedule

..\..\AppData\Local\Temp\click-val-weekday-schedule-31digq19\click\src\click\__init__.py:144: AttributeError
_____________ test_weekday_schedule_valid[sat-sun,fri-expected6] ______________

raw = 'sat-sun,fri', expected = ['sat', 'sun', 'fri']

    @pytest.mark.parametrize(
        ("raw", "expected"),
        [
            ("fri-mon", ["fri", "sat", "sun", "mon"]),
            ("mon-mon", ["mon"]),
            ("wed,mon-wed", ["wed", "mon", "tue"]),
            ("sun", ["sun"]),
            ("mon,tue,mon", ["mon", "tue"]),
            ("mon-sun", ["mon", "tue", "wed", "thu", "fri", "sat", "sun"]),
            ("sat-sun,fri", ["sat", "sun", "fri"]),
        ],
    )
    def test_weekday_schedule_valid(raw, expected):
>       param_type = click.WeekdaySchedule()

tasks\weekday-schedule\tests\test_WeekdaySchedule.py:25: 
_ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _

name = 'WeekdaySchedule'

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
E       AttributeError: WeekdaySchedule

..\..\AppData\Local\Temp\click-val-weekday-schedule-31digq19\click\src\click\__init__.py:144: AttributeError
_________________________ test_weekday_schedule_none __________________________

    def test_weekday_schedule_none():
>       param_type = click.WeekdaySchedule()

tasks\weekday-schedule\tests\test_WeekdaySchedule.py:36: 
_ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _

name = 'WeekdaySchedule'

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
E       AttributeError: WeekdaySchedule

..\..\AppData\Local\Temp\click-val-weekday-schedule-31digq19\click\src\click\__init__.py:144: AttributeError
_______________________ test_weekday_schedule_invalid[] _______________________

raw = ''

    @pytest.mark.parametrize(
        "raw",
        [
            "",
            "Sun",
            "MON",
            "mon,",
            ",mon",
            "mon,,tue",
            "sat--sun",
            "mon-tue-wed",
            "mon, fri",
            " mon",
            "mon ",
            "xxx",
            "mon-xxx",
        ],
    )
    def test_weekday_schedule_invalid(raw):
>       param_type = click.WeekdaySchedule()

tasks\weekday-schedule\tests\test_WeekdaySchedule.py:59: 
_ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _

name = 'WeekdaySchedule'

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
E       AttributeError: WeekdaySchedule

..\..\AppData\Local\Temp\click-val-weekday-schedule-31digq19\click\src\click\__init__.py:144: AttributeError
_____________________ test_weekday_schedule_invalid[Sun] ______________________

raw = 'Sun'

    @pytest.mark.parametrize(
        "raw",
        [
            "",
            "Sun",
            "MON",
            "mon,",
            ",mon",
            "mon,,tue",
            "sat--sun",
            "mon-tue-wed",
            "mon, fri",
            " mon",
            "mon ",
            "xxx",
            "mon-xxx",
        ],
    )
    def test_weekday_schedule_invalid(raw):
>       param_type = click.WeekdaySchedule()

tasks\weekday-schedule\tests\test_WeekdaySchedule.py:59: 
_ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _

name = 'WeekdaySchedule'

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
E       AttributeError: WeekdaySchedule

..\..\AppData\Local\Temp\click-val-weekday-schedule-31digq19\click\src\click\__init__.py:144: AttributeError
_____________________ test_weekday_schedule_invalid[MON] ______________________

raw = 'MON'

    @pytest.mark.parametrize(
        "raw",
        [
            "",
            "Sun",
            "MON",
            "mon,",
            ",mon",
            "mon,,tue",
            "sat--sun",
            "mon-tue-wed",
            "mon, fri",
            " mon",
            "mon ",
            "xxx",
            "mon-xxx",
        ],
    )
    def test_weekday_schedule_invalid(raw):
>       param_type = click.WeekdaySchedule()

tasks\weekday-schedule\tests\test_WeekdaySchedule.py:59: 
_ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _

name = 'WeekdaySchedule'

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
E       AttributeError: WeekdaySchedule

..\..\AppData\Local\Temp\click-val-weekday-schedule-31digq19\click\src\click\__init__.py:144: AttributeError
_____________________ test_weekday_schedule_invalid[mon,] _____________________

raw = 'mon,'

    @pytest.mark.parametrize(
        "raw",
        [
            "",
            "Sun",
            "MON",
            "mon,",
            ",mon",
            "mon,,tue",
            "sat--sun",
            "mon-tue-wed",
            "mon, fri",
            " mon",
            "mon ",
            "xxx",
            "mon-xxx",
        ],
    )
    def test_weekday_schedule_invalid(raw):
>       param_type = click.WeekdaySchedule()

tasks\weekday-schedule\tests\test_WeekdaySchedule.py:59: 
_ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _

name = 'WeekdaySchedule'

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
E       AttributeError: WeekdaySchedule

..\..\AppData\Local\Temp\click-val-weekday-schedule-31digq19\click\src\click\__init__.py:144: AttributeError
_____________________ test_weekday_schedule_invalid[,mon] _____________________

raw = ',mon'

    @pytest.mark.parametrize(
        "raw",
        [
            "",
            "Sun",
            "MON",
            "mon,",
            ",mon",
            "mon,,tue",
            "sat--sun",
            "mon-tue-wed",
            "mon, fri",
            " mon",
            "mon ",
            "xxx",
            "mon-xxx",
        ],
    )
    def test_weekday_schedule_invalid(raw):
>       param_type = click.WeekdaySchedule()

tasks\weekday-schedule\tests\test_WeekdaySchedule.py:59: 
_ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _

name = 'WeekdaySchedule'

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
E       AttributeError: WeekdaySchedule

..\..\AppData\Local\Temp\click-val-weekday-schedule-31digq19\click\src\click\__init__.py:144: AttributeError
___________________ test_weekday_schedule_invalid[mon,,tue] ___________________

raw = 'mon,,tue'

    @pytest.mark.parametrize(
        "raw",
        [
            "",
            "Sun",
            "MON",
            "mon,",
            ",mon",
            "mon,,tue",
            "sat--sun",
            "mon-tue-wed",
            "mon, fri",
            " mon",
            "mon ",
            "xxx",
            "mon-xxx",
        ],
    )
    def test_weekday_schedule_invalid(raw):
>       param_type = click.WeekdaySchedule()

tasks\weekday-schedule\tests\test_WeekdaySchedule.py:59: 
_ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _

name = 'WeekdaySchedule'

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
E       AttributeError: WeekdaySchedule

..\..\AppData\Local\Temp\click-val-weekday-schedule-31digq19\click\src\click\__init__.py:144: AttributeError
___________________ test_weekday_schedule_invalid[sat--sun] ___________________

raw = 'sat--sun'

    @pytest.mark.parametrize(
        "raw",
        [
            "",
            "Sun",
            "MON",
            "mon,",
            ",mon",
            "mon,,tue",
            "sat--sun",
            "mon-tue-wed",
            "mon, fri",
            " mon",
            "mon ",
            "xxx",
            "mon-xxx",
        ],
    )
    def test_weekday_schedule_invalid(raw):
>       param_type = click.WeekdaySchedule()

tasks\weekday-schedule\tests\test_WeekdaySchedule.py:59: 
_ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _

name = 'WeekdaySchedule'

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
E       AttributeError: WeekdaySchedule

..\..\AppData\Local\Temp\click-val-weekday-schedule-31digq19\click\src\click\__init__.py:144: AttributeError
_________________ test_weekday_schedule_invalid[mon-tue-wed] __________________

raw = 'mon-tue-wed'

    @pytest.mark.parametrize(
        "raw",
        [
            "",
            "Sun",
            "MON",
            "mon,",
            ",mon",
            "mon,,tue",
            "sat--sun",
            "mon-tue-wed",
            "mon, fri",
            " mon",
            "mon ",
            "xxx",
            "mon-xxx",
        ],
    )
    def test_weekday_schedule_invalid(raw):
>       param_type = click.WeekdaySchedule()

tasks\weekday-schedule\tests\test_WeekdaySchedule.py:59: 
_ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _

name = 'WeekdaySchedule'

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
E       AttributeError: WeekdaySchedule

..\..\AppData\Local\Temp\click-val-weekday-schedule-31digq19\click\src\click\__init__.py:144: AttributeError
___________________ test_weekday_schedule_invalid[mon, fri] ___________________

raw = 'mon, fri'

    @pytest.mark.parametrize(
        "raw",
        [
            "",
            "Sun",
            "MON",
            "mon,",
            ",mon",
            "mon,,tue",
            "sat--sun",
            "mon-tue-wed",
            "mon, fri",
            " mon",
            "mon ",
            "xxx",
            "mon-xxx",
        ],
    )
    def test_weekday_schedule_invalid(raw):
>       param_type = click.WeekdaySchedule()

tasks\weekday-schedule\tests\test_WeekdaySchedule.py:59: 
_ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _

name = 'WeekdaySchedule'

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
E       AttributeError: WeekdaySchedule

..\..\AppData\Local\Temp\click-val-weekday-schedule-31digq19\click\src\click\__init__.py:144: AttributeError
_____________________ test_weekday_schedule_invalid[ mon] _____________________

raw = ' mon'

    @pytest.mark.parametrize(
        "raw",
        [
            "",
            "Sun",
            "MON",
            "mon,",
            ",mon",
            "mon,,tue",
            "sat--sun",
            "mon-tue-wed",
            "mon, fri",
            " mon",
            "mon ",
            "xxx",
            "mon-xxx",
        ],
    )
    def test_weekday_schedule_invalid(raw):
>       param_type = click.WeekdaySchedule()

tasks\weekday-schedule\tests\test_WeekdaySchedule.py:59: 
_ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _

name = 'WeekdaySchedule'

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
E       AttributeError: WeekdaySchedule

..\..\AppData\Local\Temp\click-val-weekday-schedule-31digq19\click\src\click\__init__.py:144: AttributeError
_____________________ test_weekday_schedule_invalid[mon ] _____________________

raw = 'mon '

    @pytest.mark.parametrize(
        "raw",
        [
            "",
            "Sun",
            "MON",
            "mon,",
            ",mon",
            "mon,,tue",
            "sat--sun",
            "mon-tue-wed",
            "mon, fri",
            " mon",
            "mon ",
            "xxx",
            "mon-xxx",
        ],
    )
    def test_weekday_schedule_invalid(raw):
>       param_type = click.WeekdaySchedule()

tasks\weekday-schedule\tests\test_WeekdaySchedule.py:59: 
_ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _

name = 'WeekdaySchedule'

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
E       AttributeError: WeekdaySchedule

..\..\AppData\Local\Temp\click-val-weekday-schedule-31digq19\click\src\click\__init__.py:144: AttributeError
_____________________ test_weekday_schedule_invalid[xxx] ______________________

raw = 'xxx'

    @pytest.mark.parametrize(
        "raw",
        [
            "",
            "Sun",
            "MON",
            "mon,",
            ",mon",
            "mon,,tue",
            "sat--sun",
            "mon-tue-wed",
            "mon, fri",
            " mon",
            "mon ",
            "xxx",
            "mon-xxx",
        ],
    )
    def test_weekday_schedule_invalid(raw):
>       param_type = click.WeekdaySchedule()

tasks\weekday-schedule\tests\test_WeekdaySchedule.py:59: 
_ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _

name = 'WeekdaySchedule'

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
E       AttributeError: WeekdaySchedule

..\..\AppData\Local\Temp\click-val-weekday-schedule-31digq19\click\src\click\__init__.py:144: AttributeError
___________________ test_weekday_schedule_invalid[mon-xxx] ____________________

raw = 'mon-xxx'

    @pytest.mark.parametrize(
        "raw",
        [
            "",
            "Sun",
            "MON",
            "mon,",
            ",mon",
            "mon,,tue",
            "sat--sun",
            "mon-tue-wed",
            "mon, fri",
            " mon",
            "mon ",
            "xxx",
            "mon-xxx",
        ],
    )
    def test_weekday_schedule_invalid(raw):
>       param_type = click.WeekdaySchedule()

tasks\weekday-schedule\tests\test_WeekdaySchedule.py:59: 
_ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _

name = 'WeekdaySchedule'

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
E       AttributeError: WeekdaySchedule

..\..\AppData\Local\Temp\click-val-weekday-schedule-31digq19\click\src\click\__init__.py:144: AttributeError
__________________________ test_weekday_schedule_cli __________________________

runner = <click.testing.CliRunner object at 0x000002A5828A90D0>

    def test_weekday_schedule_cli(runner):
        seen = []
    
        @click.command()
>       @click.option("--days", type=click.WeekdaySchedule())

tasks\weekday-schedule\tests\test_WeekdaySchedule.py:68: 
_ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _

name = 'WeekdaySchedule'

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
E       AttributeError: WeekdaySchedule

..\..\AppData\Local\Temp\click-val-weekday-schedule-31digq19\click\src\click\__init__.py:144: AttributeError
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
22 failed in 0.80s
```
