"""Validate Teammate 2 feature tests and Teammate 1 reference patches against Click."""

from __future__ import annotations

import argparse
from dataclasses import asdict, dataclass
from datetime import datetime, timezone
import json
import os
from pathlib import Path
import re
import shutil
import subprocess
import sys
import tempfile

from factory import COMMIT, RELEASE, ROOT
from profiles import PROFILES


@dataclass
class CheckResult:
    name: str
    status: str  # "FAIL_AS_EXPECTED" | "PASS" | "UNEXPECTED_PASS" | "FAIL" | "PENDING"
    exit_code: int | None
    command: str
    summary: str
    output: str


@dataclass
class TaskValidation:
    task_id: str
    param_type: str
    base_commit: str
    release: str
    has_solution_patch: bool
    patch_path: str | None
    pre_patch: CheckResult
    post_patch: CheckResult
    regression: CheckResult
    overall_status: str


def _run(cmd: list[str], cwd: Path, pythonpath: Path | None = None) -> subprocess.CompletedProcess[str]:
    env = os.environ.copy()
    if pythonpath is not None:
        env["PYTHONPATH"] = str(pythonpath)
    return subprocess.run(
        cmd,
        cwd=str(cwd),
        env=env,
        capture_output=True,
        text=True,
        encoding="utf-8",
        errors="replace",
    )


def _extract_pytest_summary(output: str) -> str:
    for line in reversed(output.splitlines()):
        stripped = line.strip()
        if re.search(r"\b(passed|failed|error|errors|skipped|xfailed)\b", stripped):
            return stripped.strip("= ")
    return output.strip().splitlines()[-1] if output.strip() else "no output"


def _feature_cases(report: Path, outcome: str) -> set[str]:
    if not report.exists():
        return set()
    evidence = json.loads(report.read_text(encoding="utf-8"))
    cases = evidence["cases"]
    if evidence["errors"] or any(result != outcome for result in cases.values()):
        return set()
    return set(cases)


def _baseline_status(exit_code: int, missing_feature_cases: set[str]) -> str:
    if exit_code == 0:
        return "UNEXPECTED_PASS"
    if exit_code == 1 and missing_feature_cases:
        return "FAIL_AS_EXPECTED"
    return "FAIL"


def _verify_baseline(repo: Path) -> None:
    if not repo.exists():
        raise FileNotFoundError(
            f"Baseline Click repo not found at {repo}. "
            f"Clone https://github.com/pallets/click and checkout {COMMIT}."
        )
    head = _run(["git", "rev-parse", "HEAD"], cwd=repo)
    if head.returncode != 0 or head.stdout.strip() != COMMIT:
        raise ValueError(f"Expected {repo} at commit {COMMIT}, got {head.stdout.strip()!r}")
    dirty = _run(["git", "status", "--porcelain"], cwd=repo)
    if dirty.stdout.strip():
        raise ValueError(f"Baseline repo {repo} has uncommitted changes.")


def validate_task(slug: str, param_type: str, repo: Path, tasks_dir: Path) -> TaskValidation:
    task_dir = tasks_dir / slug
    tests_dir = task_dir / "tests"
    patch_file = task_dir / "solution.patch"

    if not tests_dir.exists():
        raise FileNotFoundError(f"Missing feature tests directory: {tests_dir}")

    rel_tests = tests_dir.relative_to(ROOT).as_posix()
    rel_patch = patch_file.relative_to(ROOT).as_posix() if patch_file.exists() else None
    feature_cmd = [sys.executable, "-m", "pytest", "-p", "no:asyncio", "--tb=line", "-q", str(tests_dir)]
    feature_cmd += ["-p", "feature_evidence", "--feature-type", param_type]
    feature_cmd_display = (
        f"PYTHONPATH=<click>/src python -m pytest -p no:asyncio --tb=line -q {rel_tests} "
        f"-p feature_evidence --feature-type {param_type}"
    )
    regression_cmd = [sys.executable, "-m", "pytest", "-p", "no:asyncio", "-q"]
    regression_cmd_display = "PYTHONPATH=src python -m pytest -p no:asyncio -q"

    tmp_root = Path(tempfile.mkdtemp(prefix=f"click-val-{slug}-"))
    worktree = tmp_root / "click"
    try:
        wt_add = _run(["git", "worktree", "add", "--detach", str(worktree), COMMIT], cwd=repo)
        if wt_add.returncode != 0:
            raise RuntimeError(f"Failed to create git worktree: {wt_add.stderr}")

        # 1. Pre-patch: feature tests MUST FAIL on clean baseline
        pre_report = tmp_root / "baseline.json"
        pre_proc = _run(
            [*feature_cmd, "--feature-evidence", str(pre_report)],
            cwd=ROOT, pythonpath=worktree / "src",
        )
        pre_out = (pre_proc.stdout + "\n" + pre_proc.stderr).strip()
        baseline_cases = _feature_cases(pre_report, "missing-feature")
        pre_status = _baseline_status(pre_proc.returncode, baseline_cases)
        pre_check = CheckResult(
            name="pre_patch_feature_tests",
            status=pre_status,
            exit_code=pre_proc.returncode,
            command=f"{feature_cmd_display} --feature-evidence baseline.json",
            summary=_extract_pytest_summary(pre_out),
            output=pre_out.replace(str(worktree), "<click>"),
        )

        if not patch_file.exists():
            pending = CheckResult(
                name="pending",
                status="PENDING",
                exit_code=None,
                command="",
                summary="Awaiting Teammate 1 solution.patch",
                output="",
            )
            overall = "BASELINE_VERIFIED_AWAITING_PATCH" if pre_status == "FAIL_AS_EXPECTED" else "FAILED"
            return TaskValidation(
                task_id=slug,
                param_type=param_type,
                base_commit=COMMIT,
                release=RELEASE,
                has_solution_patch=False,
                patch_path=None,
                pre_patch=pre_check,
                post_patch=CheckResult(**{**asdict(pending), "name": "post_patch_feature_tests"}),
                regression=CheckResult(**{**asdict(pending), "name": "click_regression_suite"}),
                overall_status=overall,
            )

        # Apply Teammate 1's reference patch
        apply_proc = _run(["git", "apply", str(patch_file.resolve())], cwd=worktree)
        if apply_proc.returncode != 0:
            raise RuntimeError(f"git apply failed for {patch_file}: {apply_proc.stderr}")

        # 2. Post-patch: feature tests MUST PASS
        post_report = tmp_root / "patched.json"
        post_proc = _run(
            [*feature_cmd, "--feature-evidence", str(post_report)],
            cwd=ROOT, pythonpath=worktree / "src",
        )
        post_out = (post_proc.stdout + "\n" + post_proc.stderr).strip()
        post_cases = _feature_cases(post_report, "passed")
        same_tests_passed = bool(post_cases) and post_cases == baseline_cases
        post_status = "PASS" if post_proc.returncode == 0 and same_tests_passed else "FAIL"
        post_check = CheckResult(
            name="post_patch_feature_tests",
            status=post_status,
            exit_code=post_proc.returncode,
            command=f"{feature_cmd_display} --feature-evidence patched.json",
            summary=_extract_pytest_summary(post_out),
            output=post_out,
        )

        # 3. Regression: Click's existing test suite MUST PASS
        reg_proc = _run(regression_cmd, cwd=worktree, pythonpath=worktree / "src")
        reg_out = (reg_proc.stdout + "\n" + reg_proc.stderr).strip()
        reg_status = "PASS" if reg_proc.returncode == 0 else "FAIL"
        reg_check = CheckResult(
            name="click_regression_suite",
            status=reg_status,
            exit_code=reg_proc.returncode,
            command=regression_cmd_display,
            summary=_extract_pytest_summary(reg_out),
            output=reg_out,
        )

        overall = (
            "PASSED"
            if pre_status == "FAIL_AS_EXPECTED" and post_status == "PASS" and reg_status == "PASS"
            else "FAILED"
        )
        return TaskValidation(
            task_id=slug,
            param_type=param_type,
            base_commit=COMMIT,
            release=RELEASE,
            has_solution_patch=True,
            patch_path=rel_patch,
            pre_patch=pre_check,
            post_patch=post_check,
            regression=reg_check,
            overall_status=overall,
        )
    finally:
        _run(["git", "worktree", "remove", "--force", str(worktree)], cwd=repo)
        shutil.rmtree(tmp_root, ignore_errors=True)


def _render_task_markdown(result: TaskValidation, generated_at: str) -> str:
    lines = [
        f"# Validation Report: `{result.task_id}` (`click.{result.param_type}`)",
        "",
        f"- **Generated (UTC):** {generated_at}",
        f"- **Click Version / Commit:** `{result.release}` (`{result.base_commit}`)",
        f"- **Solution Patch Present:** `{result.has_solution_patch}`",
        f"- **Overall Status:** **{result.overall_status}**",
        "",
        "## Check Summary",
        "",
        "| Check | Status | Exit Code | Summary |",
        "| --- | --- | --- | --- |",
        f"| Pre-patch feature tests | `{result.pre_patch.status}` | `{result.pre_patch.exit_code}` | {result.pre_patch.summary} |",
        f"| Post-patch feature tests | `{result.post_patch.status}` | `{result.post_patch.exit_code}` | {result.post_patch.summary} |",
        f"| Click regression suite | `{result.regression.status}` | `{result.regression.exit_code}` | {result.regression.summary} |",
        "",
        "## Recorded Outputs",
        "",
        "### 1. Pre-patch Feature Tests (Baseline)",
        f"Command: `{result.pre_patch.command}`",
        "```text",
        result.pre_patch.output,
        "```",
    ]
    if result.has_solution_patch:
        lines.extend(
            [
                "",
                "### 2. Post-patch Feature Tests",
                f"Command: `{result.post_patch.command}`",
                "```text",
                result.post_patch.output,
                "```",
                "",
                "### 3. Click Regression Suite (Post-patch)",
                f"Command: `{result.regression.command}`",
                "```text",
                result.regression.output,
                "```",
            ]
        )
    return "\n".join(lines) + "\n"


def _render_summary_markdown(results: list[TaskValidation], generated_at: str) -> str:
    lines = [
        "# Coding Task Factory — Teammate 2 Validation Summary",
        "",
        f"- **Generated (UTC):** {generated_at}",
        f"- **Click Baseline:** `{RELEASE}` at `{COMMIT}`",
        "",
        "| Task | Type | Patch | Pre-patch | Post-patch | Regression | Overall |",
        "| --- | --- | --- | --- | --- | --- | --- |",
    ]
    for r in results:
        patch_col = f"`{r.patch_path}`" if r.patch_path else "_missing_"
        pre_col = f"`{r.pre_patch.status}` ({r.pre_patch.summary})"
        post_col = (
            f"`{r.post_patch.status}` ({r.post_patch.summary})"
            if r.has_solution_patch
            else f"`{r.post_patch.status}`"
        )
        reg_col = (
            f"`{r.regression.status}` ({r.regression.summary})"
            if r.has_solution_patch
            else f"`{r.regression.status}`"
        )
        lines.append(
            f"| `{r.task_id}` | `click.{r.param_type}` | {patch_col} | "
            f"{pre_col} | {post_col} | {reg_col} | **{r.overall_status}** |"
        )
    lines.extend(
        [
            "",
            "## Reproduction & Harbor Commands",
            "",
            "- **Validate all tasks:** `python validate.py`",
            "- **Validate one task:** `python validate.py --task <slug>`",
            "- **Run feature tests directly (Harbor container):** `python -m pytest -p no:asyncio -q tasks/<slug>/tests`",
        ]
    )
    return "\n".join(lines) + "\n"


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--repo", type=Path, default=ROOT / "upstream" / "click")
    parser.add_argument("--tasks", type=Path, default=ROOT / "tasks")
    parser.add_argument(
        "--task",
        choices=[p.slug for p in PROFILES],
        help="Validate a single task (default: all tasks)",
    )
    parser.add_argument(
        "--out",
        type=Path,
        default=ROOT / "validation",
        help="Directory for consolidated validation summary",
    )
    args = parser.parse_args()

    _verify_baseline(args.repo)
    selected = [p for p in PROFILES if args.task in (None, p.slug)]
    generated_at = datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")

    results: list[TaskValidation] = []
    for profile in selected:
        print(f"Validating {profile.slug} (click.{profile.name})...")
        res = validate_task(profile.slug, profile.name, args.repo, args.tasks)
        results.append(res)

        task_dir = args.tasks / profile.slug
        (task_dir / "validation.json").write_text(
            json.dumps({"generated_at": generated_at, **asdict(res)}, indent=2) + "\n",
            encoding="utf-8",
        )
        (task_dir / "validation.md").write_text(
            _render_task_markdown(res, generated_at),
            encoding="utf-8",
        )
        print(
            f"  -> {res.overall_status} "
            f"(pre={res.pre_patch.status}, post={res.post_patch.status}, reg={res.regression.status})"
        )

    args.out.mkdir(parents=True, exist_ok=True)
    (args.out / "summary.json").write_text(
        json.dumps(
            {
                "generated_at": generated_at,
                "release": RELEASE,
                "base_commit": COMMIT,
                "tasks": [asdict(r) for r in results],
            },
            indent=2,
        )
        + "\n",
        encoding="utf-8",
    )
    (args.out / "summary.md").write_text(
        _render_summary_markdown(results, generated_at),
        encoding="utf-8",
    )

    if any(r.overall_status == "FAILED" for r in results):
        sys.exit(1)


if __name__ == "__main__":
    main()
