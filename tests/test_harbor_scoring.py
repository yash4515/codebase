import json
from pathlib import Path
import runpy

import pytest


score = runpy.run_path(str(
    Path(__file__).resolve().parents[1] / "tasks/retry-delay/tests/score.py"
))["score"]


def report(cases, rc):
    return {"exit_code": rc, "cases": cases, "errors": []}


@pytest.mark.parametrize(("regression", "feature", "expected"), [
    (report({"r": "passed"}, 0), report({"a": "failed", "b": "failed"}, 1), 0),
    (report({"r": "passed"}, 0), report({"a": "passed", "b": "failed"}, 1), 0.5),
    (report({"r": "passed", "extra": "passed"}, 0), report({"a": "passed", "b": "passed"}, 0), 1),
    (report({"r": "failed"}, 1), report({"a": "passed", "b": "passed"}, 0), 0),
    (report({"r": "passed"}, 0), report({"wrong": "passed", "other": "passed"}, 0), None),
    (report({"wrong": "passed"}, 0), report({"a": "passed", "b": "passed"}, 0), None),
    (report({"r": "passed"}, 0), report({}, 4), None),
    (report({"r": "passed"}, 0), report({"a": "skipped", "b": "passed"}, 0), None),
])
def test_reward(tmp_path, regression, feature, expected):
    for name, payload in {
        "regression": regression, "feature": feature,
        "pass_to_pass": ["r"], "fail_to_pass": ["a", "b"],
    }.items():
        (tmp_path / f"{name}.json").write_text(json.dumps(payload), encoding="utf-8")
    if expected is None:
        with pytest.raises(ValueError):
            score(tmp_path, tmp_path)
    else:
        assert score(tmp_path, tmp_path) == expected
