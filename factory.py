"""Generate feature instructions from a pinned, clean Click checkout."""

import argparse
from pathlib import Path
import subprocess

from profiles import PROFILES, Profile
from packaging_inputs import package_files
from variations import make_rule


ROOT = Path(__file__).resolve().parent
RELEASE = "8.5.1"
COMMIT = "cf19179e8e2fd54c601378cec9e0d21bb12b6fb1"
REPOSITORY = "https://github.com/pallets/click"


def git(repo: Path, *args: str) -> str:
    result = subprocess.run(
        ["git", "-C", str(repo), *args], capture_output=True, encoding="utf-8"
    )
    if result.returncode:
        raise ValueError(result.stderr.strip())
    return result.stdout.strip()


def instructions(profile: Profile) -> str:
    examples = "\n".join(
        f"| `{value!r}` | `{expected!r}` |" for value, expected in profile.valid
    )
    invalid = ", ".join(f"`{value!r}`" for value in profile.invalid)
    return f"""# Add `click.{profile.name}`

{profile.purpose} Work in Click {RELEASE} at commit `{COMMIT}`.

## Public API

Expose `click.{profile.name}()` as a zero-argument Click parameter type. A command
author can use `@click.option("{profile.option}", type=click.{profile.name}())`.
The option consumes one argument and passes a value of type `{profile.result_type}` to the callback.

## Conversion rules

{profile.grammar}

Direct calls to the type must support the same string conversions without a command context.
Passing an already converted result through the type again must preserve its value.
An omitted optional value with the default of `None` must reach the callback as `None`.

## Examples

Inputs below represent the contents of a single option argument.

| Input string | Python value received by the callback |
| --- | --- |
{examples}

Invalid inputs include {invalid}. Direct conversion must raise `click.BadParameter`.
Through the CLI, invalid input must exit with status 2, identify `{profile.option}` in
the diagnostic, and prevent the callback from running. Existing option types
must continue to pass the repository's regression tests.
"""


def generate(repo: Path, output: Path, selected: list[Profile], batch: int | None = None) -> None:
    if git(repo, "rev-parse", "HEAD") != COMMIT:
        raise ValueError(f"Check out Click {RELEASE} at {COMMIT} first.")
    if git(repo, "status", "--porcelain"):
        raise ValueError("Click checkout contains changes. Use a clean baseline clone.")
    if output.resolve().is_relative_to(repo.resolve()):
        raise ValueError("Choose an output directory outside the baseline checkout.")

    public_api = git(repo, "show", "HEAD:src/click/__init__.py")
    files = {}
    for profile in selected:
        if profile.name in public_api:
            raise ValueError(f"{profile.name} already appears in the baseline public API.")
        task = output / profile.slug
        rule = make_rule(profile, batch) if batch is not None else None
        files.update({task / name: text for name, text in package_files(ROOT, repo, profile, rule).items()})
        files[task / "instruction.md"] = instructions(profile)
        if rule is not None:
            files[task / "instruction.md"] += (
                f"\n## Optional behavior\n\nAccept the keyword-only constructor flag "
                f"`{rule.flag}=False`. When enabled, apply the following rule after conversion. "
                f"{rule.requirement} The default behavior follows the examples above.\n"
            )
        files[task / "task.toml"] = (
            'schema_version = "1.4"\n\n[metadata]\n'
            f'repository = "{REPOSITORY}"\nbase_commit = "{COMMIT}"\n'
            f'license = "BSD-3-Clause"\ntask_id = "{profile.slug}"\n'
        )
        if batch is not None:
            files[task / "task.toml"] += f"batch = {batch}\n"

    for path, content in files.items():
        if path.exists() and path.read_text(encoding="utf-8") != content:
            raise ValueError(f"{path} has different contents. Choose a fresh --out directory.")
    for path, content in files.items():
        if not path.exists():
            path.parent.mkdir(parents=True, exist_ok=True)
            with path.open("x", encoding="utf-8", newline="\n") as stream:
                stream.write(content)
        if path.name == "instruction.md":
            print(path)


def main() -> None:
    cli = argparse.ArgumentParser(description=__doc__)
    commands = cli.add_subparsers(dest="command", required=True)
    command = commands.add_parser("generate", help="build complete Harbor task packages")
    command.add_argument("--repo", type=Path, default=ROOT / "upstream" / "click")
    command.add_argument("--out", type=Path, default=ROOT / "tasks")
    command.add_argument("--task", choices=[p.slug for p in PROFILES], help="generate one task (default: all five)")
    command.add_argument("--batch", type=int, help="synthesize a repeatable batch of feature-rule variants")
    args = cli.parse_args()
    try:
        output = args.out / f"batch-{args.batch}" if args.batch is not None else args.out
        generate(args.repo, output, [p for p in PROFILES if args.task in (None, p.slug)], args.batch)
    except (OSError, ValueError) as error:
        cli.exit(1, f"Generation failed: {error}\n")


if __name__ == "__main__":
    main()
