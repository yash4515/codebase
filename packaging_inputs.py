"""Build Harbor package contents from Click source, feature recipes and test suites."""

from difflib import unified_diff
import json
import os
from pathlib import Path
import subprocess
import sys
import tempfile

from profiles import Profile
from variations import Rule


def render_patch(repo: Path, root: Path, profile: Profile, rule: Rule | None) -> str:
    source = subprocess.check_output(
        ["git", "-C", str(repo), "show", "HEAD:src/click/types.py"]
    ).decode()
    exports = subprocess.check_output(
        ["git", "-C", str(repo), "show", "HEAD:src/click/__init__.py"]
    ).decode()
    recipe = (root / "recipes" / f"{profile.slug}.py.txt").read_text(encoding="utf-8")
    if rule is not None:
        recipe = rule.implementation(recipe)
    anchor = "class _NumberParamTypeBase("
    export = "from .types import File as File"
    if source.count(anchor) != 1 or exports.count(export) != 1:
        raise ValueError("Missing Click integration point")
    updated = source.replace(anchor, recipe.rstrip() + "\n\n\n" + anchor)
    public = exports.replace(export, f"from .types import {profile.name} as {profile.name}\n{export}")
    patch = []
    for filename, before, after in (("__init__.py", exports, public), ("types.py", source, updated)):
        path = f"src/click/{filename}"
        patch.extend(unified_diff(before.splitlines(True), after.splitlines(True), "a/" + path, "b/" + path))
    return "".join(patch)


def package_files(root: Path, repo: Path, profile: Profile, rule: Rule | None = None) -> dict[str, str]:
    prototype = root / "inputs/shared"
    suite = root / "inputs/cases"
    filename = f"test_{profile.name}.py"
    files = {name: (prototype / name).read_text(encoding="utf-8") for name in (
        "environment/Dockerfile", "solution/solve.sh", "tests/harbor_cases.py",
        "tests/score.py", "tests/pass_to_pass.json", "tests/test.sh",
    )}
    files["tests/test.sh"] = files["tests/test.sh"].replace("test_DurationSeconds.py", filename)
    files[f"tests/{filename}"] = (suite / filename).read_text(encoding="utf-8")
    if rule is not None:
        files[f"tests/{filename}"] += rule.tests(profile)
    env = {**os.environ, "PYTHONPATH": str((repo / "src").resolve()),
           "PYTEST_DISABLE_PLUGIN_AUTOLOAD": "1", "PYTEST_ADDOPTS": ""}
    with tempfile.TemporaryDirectory() as directory:
        (Path(directory) / filename).write_text(files[f"tests/{filename}"], encoding="utf-8")
        collected = subprocess.run(
            [sys.executable, "-m", "pytest", "--collect-only", "-q", "-p", "no:cacheprovider",
             "--rootdir=.", filename], cwd=directory, env=env, capture_output=True, text=True,
        )
    ids = [line for line in collected.stdout.splitlines() if line.startswith(filename + "::")]
    if collected.returncode or not ids or len(ids) != len(set(ids)):
        raise ValueError(f"Feature test collection failed for {profile.slug}: {collected.stdout} {collected.stderr}")
    files["tests/fail_to_pass.json"] = json.dumps(ids, indent=2) + "\n"
    patch = ((root / "inputs/retry-delay.patch").read_text(encoding="utf-8")
             if profile.slug == "retry-delay" and rule is None else render_patch(repo, root, profile, rule))
    files["solution/solution.patch"] = files["solution.patch"] = patch
    return files
