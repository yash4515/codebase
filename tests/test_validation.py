import sys

import pytest

from factory import ROOT
from validate import _baseline_status, _feature_cases, _run


@pytest.mark.parametrize(
    ("second_test", "options", "expected"),
    [
        ("click.MissingType()", [], "FAIL_AS_EXPECTED"),
        ("click.OtherType()", [], "FAIL"),
        ("assert False", [], "FAIL"),
        ("pass", [], "FAIL"),
        ("pytest.skip()", [], "FAIL"),
        ("click.MissingType()", ["-x"], "FAIL"),
        ("click.MissingType()", ["--invalid-pytest-option"], "FAIL"),
    ],
)
def test_baseline_requires_every_case_to_fail_on_the_missing_api(
    tmp_path, monkeypatch, second_test, options, expected
):
    monkeypatch.setenv("PYTEST_DISABLE_PLUGIN_AUTOLOAD", "1")
    monkeypatch.delenv("PYTEST_ADDOPTS", raising=False)
    # Stand in for a Click checkout without the requested API.
    (tmp_path / "click.py").write_text("", encoding="utf-8")
    suite = tmp_path / "test_feature.py"
    suite.write_text(
        "import click\nimport pytest\n\n"
        "def test_one():\n    click.MissingType()\n\n"
        f"def test_two():\n    {second_test}\n",
        encoding="utf-8",
    )
    report = tmp_path / "evidence.json"
    result = _run(
        [sys.executable, "-m", "pytest", "-q", "-p", "feature_evidence",
         "--feature-type", "MissingType", "--feature-evidence", str(report),
         *options, str(suite)],
        cwd=ROOT, pythonpath=tmp_path,
    )
    assert _baseline_status(result.returncode, _feature_cases(report, "missing-feature")) == expected
