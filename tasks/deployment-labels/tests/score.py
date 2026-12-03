"""Score completed pytest runs against the two task manifests."""

import json
from pathlib import Path
import sys


def load_cases(report, manifest, *, allow_extra):
    data = json.loads(report.read_text(encoding="utf-8"))
    ids = json.loads(manifest.read_text(encoding="utf-8"))
    if not isinstance(ids, list) or not ids or len(ids) != len(set(ids)):
        raise ValueError(f"{manifest.name}: expected a nonempty list of unique node IDs")
    expected = set(ids)
    cases = data["cases"]
    if data["errors"] or data["exit_code"] not in (0, 1):
        raise ValueError(f"{report.name}: pytest did not complete normally: {data['errors']}")
    if set(cases.values()) - {"passed", "failed", "skipped"}:
        raise ValueError(f"{report.name}: unknown test outcome")
    if (data["exit_code"] == 1) != ("failed" in cases.values()):
        raise ValueError(f"{report.name}: exit code disagrees with recorded outcomes")
    missing = expected - cases.keys()
    extra = cases.keys() - expected
    if missing or (extra and not allow_extra):
        raise ValueError(f"{report.name}: manifest mismatch; missing={sorted(missing)[:3]}, extra={sorted(extra)[:3]}")
    return cases, expected


def score(logs, tests):
    regressions, required = load_cases(
        logs / "regression.json", tests / "pass_to_pass.json", allow_extra=True,
    )
    features, expected = load_cases(
        logs / "feature.json", tests / "fail_to_pass.json", allow_extra=False,
    )
    if any(features[node] == "skipped" for node in expected):
        raise ValueError("Required feature case skipped")
    if "failed" in regressions.values() or any(regressions[node] != "passed" for node in required):
        return 0.0
    return sum(features[node] == "passed" for node in expected) / len(expected)


if __name__ == "__main__":
    directory = Path(sys.argv[1])
    reward = score(directory, Path(__file__).resolve().parent)
    (directory / "reward.txt").write_text(f"{reward:.12g}\n", encoding="utf-8")
    print(f"Manifest-verified reward: {reward:.12g}")
