# Coding Task Factory

Team **SKY-V** is building a task generator for **Track 1 of the Innodata Frontier AI Hackathon 2026**. The project uses Pallets' Click, a Python toolkit for building command-line interfaces. Each task asks a coding agent to add a public parameter type. For example, a command using `click.DurationSeconds()` should receive the integer `3723` when a user enters `--delay 1h2m3s`.

**Status on 3 December 2026.** All five generated packages passed their Docker acceptance trials. Across 125 feature cases the clean Click baseline earned five zero rewards and the patched oracle earned five full rewards. The verifier also detected a deliberately incorrect reference implementation. [Trial logs and timings](submission/evidence/trials.json) · [Submission checklist](#submission-checklist)

## Hackathon brief

The organizers ask teams to choose one of three repositories — Click, Zod, or JsonCpp — and build a reusable pipeline that produces five substantively different feature-development tasks. Every task starts at a real, clean commit with a passing existing test suite. It must introduce new behavior, identify its starting commit, and include a reference implementation, feature tests, and regression checks in the repository's native language and test framework. Judges assess repeatability, validation evidence, and task quality and novelty. [Participant guide and technical specifications](https://docs.google.com/document/d/1dk_C057AJFQsL5UzmNZ1YoQB7AWSml7go0NUrX-UrCM/edit)

| Milestone | Date shown by the organizers |
| --- | --- |
| Team formation closes | 6 December 2026, 4:06 PM IST |
| Prototype submission closes | **6 December 2026, 11:55 PM IST** |
| Evaluation | 7–14 December 2026 |
| Live finalist presentations | 20 December 2026 |

Use the team dashboard for schedule updates and the organizer's template for the submission deck. [Event roadmap](https://hack2skill.com/event/innodata/dashboard/roadmap) · [Submission deck template](https://docs.google.com/presentation/d/1fXZJ86GvJ-UnR4C7CkeWoTnzNqC7-gznV7efty8Su50/edit)

## The five tasks

Each row links to the agent-facing specification. Each task starts independently from **Click 8.5.1**, commit `cf19179e8e2fd54c601378cec9e0d21bb12b6fb1`. The upstream license is BSD-3-Clause. [Pinned Click source](https://github.com/pallets/click/tree/cf19179e8e2fd54c601378cec9e0d21bb12b6fb1) · [Upstream license](https://github.com/pallets/click/blob/cf19179e8e2fd54c601378cec9e0d21bb12b6fb1/LICENSE.txt)

| Task | Example option input | Python value received by the callback | Local evidence |
| --- | --- | --- | --- |
| [Retry delay](tasks/retry-delay/instruction.md) · `DurationSeconds` | `--delay 1h2m3s` | `3723` | 42 fail on baseline, 42 pass with patch |
| [Weekday schedule](tasks/weekday-schedule/instruction.md) · `WeekdaySchedule` | `--days fri-mon` | `['fri', 'sat', 'sun', 'mon']` | 22 fail on baseline, 22 pass with patch |
| [Deployment labels](tasks/deployment-labels/instruction.md) · `LabelMap` | `--labels env=prod` | `{'env': 'prod'}` | 17 fail on baseline, 17 pass with patch |
| [Worker port span](tasks/worker-port-span/instruction.md) · `PortSpan` | `--ports 001..010` | `(1, 10)` | 23 fail on baseline, 23 pass with patch |
| [Report columns](tasks/report-columns/instruction.md) · `ColumnProjection` | `--columns id,name,-id,id` | `['name', 'id']` | 21 fail on baseline, 21 pass with patch |

The tasks exercise different rules behind the same Click interface. Durations combine units, weekday ranges wrap around a weekly cycle, labels reject duplicate keys, port spans enforce bounds and ordering, and column selections apply edits in sequence. Every brief also specifies direct Python conversion, treatment of an omitted option, and CLI error behavior.

## Run locally

Use Git and Python 3.13 to reproduce the team's setup. From a terminal with access to the team repository, clone the factory and the pinned upstream release.

```sh
git clone https://github.com/yash4515/codebase.git
cd codebase
git clone --depth 1 --branch 8.5.1 https://github.com/pallets/click.git upstream/click
git -C upstream/click rev-parse HEAD
python -m venv .venv
```

Check that the printed hash matches the 40-character commit above. Activate the environment with `.\.venv\Scripts\Activate.ps1` in PowerShell or `source .venv/bin/activate` in Bash. Run the remaining commands from the factory repository root.

```sh
python -m pip install "pytest==9.0.2" -e ./upstream/click
python factory.py generate --task retry-delay
python -m pytest -q tests/test_validation.py
python validate.py --task retry-delay --out validation/retry-delay-run
```

The generator prints the path to the task's `instruction.md`. The validator should report `PASSED` for retry delay. The `--out` argument gives this one-task run its own summary directory. Per-task reports are refreshed in `tasks/retry-delay/`.

To generate all five complete Harbor packages and refresh the shared five-task report, run:

```sh
python factory.py generate
python validate.py
```

For a separate copy of the complete packages, use `python factory.py generate --out generated-tasks`. Keep the upstream checkout clean and choose an output directory outside it. If an existing brief has been edited, the generator reports the conflict so the team can review it.

## How generation and validation work

1. **Describe a feature.** Each profile declares a task ID, public type, option name, input rules, return type, and examples. The generator checks the baseline SHA, working tree, and upstream public API before writing `instruction.md` and `task.toml`. The profiles are deterministic. Running the factory requires no model service or API key. [Profiles](profiles.py) · [Generator](factory.py)
2. **Build the package.** The factory reads source files at the pinned Git commit, integrates the selected conversion recipe, emits a unified patch, collects exact pytest case IDs, and writes the instruction, environment, solution and verifier. Shared inputs live separately from generated packages. The published retry-delay sample retains its reviewed patch. [Package builder](packaging_inputs.py)
3. **Verify the failure on clean Click.** The validator creates a temporary Git worktree. Its pytest plugin records each collected case and checks that it fails because Click lacks the exact public type named in the brief. A skipped case, unrelated exception, or invalid pytest command fails this check. [Validator](validate.py) · [Pytest evidence plugin](feature_evidence.py)
4. **Verify the solution.** When a patch exists, the validator applies it in the worktree, requires the same feature tests to pass, and runs Click's default suite. It writes per-task logs and an aggregate summary. Read each task's status: `BASELINE_VERIFIED_AWAITING_PATCH` means only the baseline stage has completed. [Machine-readable summary](validation/summary.json)

The retry-delay review caught a real edge case: an input with 4,500 leading zeroes followed by `1s` must evaluate to one second. Two regression cases now cover long components. The recorded patched Click suite had **2,400 passes, 107 skips, and one expected failure**. Click's default configuration deselected 31,000 stress cases. These are local pytest results. [Retry-delay run log](tasks/retry-delay/validation.md)

## Harbor packaging and trials

All five packages use the same verifier protocol. The participant guide specifies Harbor **0.25.x**, a running Docker engine, and a self-contained task directory. The following is the target layout for each finished package. [Harbor task interface](https://docs.harborframework.com/tasks/overview)

```text
<task-id>/
  instruction.md
  task.toml
  environment/Dockerfile
  solution/solve.sh
  solution/solution.patch
  tests/test.sh
  tests/test_<Feature>.py
  tests/fail_to_pass.json
  tests/pass_to_pass.json
```

Build the Docker image at the pinned Click commit. Keep the answer patch and evaluator tests out of the agent's starting checkout. Have `solve.sh` apply the reference patch and `test.sh` run both feature and regression checks. The JSON lists identify feature cases expected to change from fail to pass and existing cases expected to pass both times. The verifier writes its numeric reward to `/logs/verifier/reward.txt`. Tests must run without credentials or external network calls.

To reproduce the retry-delay results, install Harbor in a separate environment and run the organizer's two trials:

```sh
python -m pip install "harbor==0.25.*"
harbor run -p tasks/retry-delay -a nop -k 1 -o jobs/nop --no-delete -y
harbor run -p tasks/retry-delay -a oracle -k 1 -o jobs/oracle --no-delete -y
```

The **nop** agent leaves Click untouched. Expect reward **0**, with every feature test failing and existing regression checks passing. The **oracle** applies the solution. Expect reward **1**, with both groups passing. For a partial solution, any regression failure gives zero. Otherwise the reward is the fraction of passing feature tests. A null reward indicates a trial or environment failure and needs investigation.

## Generating further batches

Run the following command from the factory root. Change the batch number to generate a reproducible set of behavior rules. The batch ID is recorded in each task manifest.

```sh
python factory.py generate --batch 17 --out generated
harbor run -p generated/batch-17 -a nop -k 1
harbor run -p generated/batch-17 -a oracle -k 1
```

For example, the duration rule rounds up to a generated interval; the weekday rule removes a maintenance day after expanding ranges. The same rule specification supplies the new requirements, integration code and CLI test vectors. Each task starts from the original Click commit independently. [Technical explanation](submission/technical.md)

## Submission checklist

- [x] Provide runnable generator source, setup commands, five feature briefs, and pinned baseline metadata.
- [x] Provide feature tests and local baseline evidence for all five tasks. [Local results](validation/summary.md)
- [x] Validate the retry-delay reference solution. [Run log](tasks/retry-delay/validation.md)
- [x] Generate all five Harbor packages from a clean clone and verify their reference implementations. [Packages](tasks)
- [x] Save trial logs, rewards, timings, and failure cases. [Docker evidence](submission/evidence) · [Mutation failure log](submission/evidence/retry-delay/mutation/feature.log)
- [x] Provide the [technical explanation](submission/technical.md) and official-template submission deck. [PowerPoint](submission/SKY-V-Coding-Task-Factory.pptx) · [PDF](submission/SKY-V-Coding-Task-Factory.pdf)
- [x] Record the [end-to-end walkthrough](submission/walkthrough.mp4).
- [ ] Submit the materials through the event dashboard and confirm receipt. The repository contains no portal receipt.
