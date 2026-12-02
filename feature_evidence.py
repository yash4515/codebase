"""Pytest plugin used by validate.py in an isolated feature-test process."""

import json
from pathlib import Path

import click
import pytest


def pytest_addoption(parser):
    parser.addoption("--feature-evidence", required=True)
    parser.addoption("--feature-type", required=True)


def pytest_configure(config):
    config.pluginmanager.register(FeatureEvidence(config))


class FeatureEvidence:
    def __init__(self, config):
        self.path = Path(config.getoption("--feature-evidence"))
        self.feature = config.getoption("--feature-type")
        self.cases = {}
        self.errors = []

    def pytest_itemcollected(self, item):
        # Recorded before selection, so a filtered or interrupted run is incomplete.
        self.cases[item.nodeid] = "unrun"

    def pytest_collectreport(self, report):
        if not report.passed:
            self.errors.append(report.nodeid)

    @pytest.hookimpl(hookwrapper=True)
    def pytest_runtest_makereport(self, item, call):
        report = (yield).get_result()
        if call.when != "call":
            if not report.passed:
                self.errors.append(f"{item.nodeid} ({call.when})")
            return
        error = call.excinfo.value if call.excinfo else None
        if (report.failed and isinstance(error, AttributeError)
                and error.obj is click and error.name == self.feature):
            self.cases[item.nodeid] = "missing-feature"
        else:
            self.cases[item.nodeid] = report.outcome

    def pytest_sessionfinish(self):
        self.path.write_text(json.dumps({"cases": self.cases, "errors": self.errors}),
                             encoding="utf-8")
