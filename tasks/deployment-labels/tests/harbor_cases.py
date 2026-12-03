"""Pytest plugin that records native node IDs and distinguishes test and runner failures."""

import json
from pathlib import Path


def pytest_addoption(parser):
    parser.addoption("--case-report", required=True)


def pytest_configure(config):
    config.pluginmanager.register(CaseReport(Path(config.getoption("--case-report"))))


class CaseReport:
    def __init__(self, path):
        self.path = path
        self.cases = {}
        self.errors = []

    def pytest_collectreport(self, report):
        if report.failed:
            self.errors.append(f"Collection failed: {report.nodeid}")

    def pytest_runtest_logreport(self, report):
        if report.when != "call" and report.failed:
            self.errors.append(f"{report.when} failed: {report.nodeid}")
        if report.when == "call" or (report.when == "setup" and report.skipped):
            if report.nodeid in self.cases:
                self.errors.append(f"Duplicate result: {report.nodeid}")
            self.cases[report.nodeid] = report.outcome

    def pytest_sessionfinish(self, session, exitstatus):
        self.path.write_text(json.dumps({
            "exit_code": int(exitstatus), "errors": self.errors, "cases": self.cases,
        }), encoding="utf-8")
