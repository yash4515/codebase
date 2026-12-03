# How the Click task factory works

The factory reads a local checkout of Pallets' Click and produces independent feature-development assignments. Each package adds a public `ParamType` through Click's normal Python and CLI interfaces. The five families exercise arithmetic, cyclic ranges, key-value parsing, interval validation and ordered list edits. Click supplies the conversion interface, command runner and existing regression tests. The team supplies the feature contracts and rule families.

## Inputs and reproducibility

The factory requires a clean checkout at `cf19179e8e2fd54c601378cec9e0d21bb12b6fb1`. It verifies the commit and working tree and checks its public exports for collisions. The release pin supplies known integration points in `types.py` and `__init__.py`. A different Click version requires adapting and validating those integration points and collecting its own baseline regression manifest.

The default command rebuilds the five submitted examples. Additional numbered batches combine a task family with a deterministic policy selected from the batch number and task ID. The builder emits the optional constructor behavior, matching instruction, reference implementation and independent expected values. It then collects pytest IDs from the tests it actually emitted. Shared Docker and verifier files come from `inputs/shared`, independently of the output directory. Four default patches are rendered from upstream source and conversion recipes. The default retry-delay package preserves the team's previously validated patch; its generated batch variants use the duration recipe.

| Family | Base behavior | What a generated policy changes |
| --- | --- | --- |
| Retry delay | Sum hours, minutes and seconds | Round up to a batch-specific time quantum, preserving zero |
| Weekday schedule | Expand inclusive ranges across Sunday | Exclude a chosen maintenance day after expansion |
| Deployment labels | Parse unique, case-sensitive keys | Supply a pool default while preserving an explicit override |
| Worker ports | Validate an inclusive port interval | Reserve a minimum block size and cap it at port 65535 |
| Report columns | Apply ordered additions and removals | Place a required key first, exactly once |

Changing a batch can produce overlapping values in a bounded domain such as the seven weekdays. The five families represent five different behaviors within each batch. The generator does not claim to discover arbitrary new product features in an unfamiliar codebase.

## Validation and evidence

Local validation runs the tests in disposable Git worktrees and checks the specific missing Click type on the baseline. Harbor starts fresh Docker environments for the untouched baseline and the oracle. The verifier requires the exact feature IDs and all 2,434 passing upstream IDs from the pinned Linux baseline. The upstream default suite also contains skips, an expected failure, and stress tests deselected by Click. The scorer distinguishes failed assertions from an unusable runner. A failed regression earns zero; otherwise the score is the fraction of feature cases passing.

| Submitted feature | Original Click | With reference patch | Harbor rewards, nop / oracle |
| --- | ---: | ---: | --- |
| Retry delay | 42 failed | 42 passed | 0 / 1 |
| Weekday schedule | 22 failed | 22 passed | 0 / 1 |
| Deployment labels | 17 failed | 17 passed | 0 / 1 |
| Worker ports | 23 failed | 23 passed | 0 / 1 |
| Report columns | 21 failed | 21 passed | 0 / 1 |

The eleven recorded experiments include ten acceptance trials and one mutation. Changing the minute multiplier from 60 to 59 caused eight feature cases and seven cases in the patched repository suite to fail, earning zero. Each task folder under `evidence/` contains feature and regression logs and the reward file. The index records UTC start and end times, elapsed seconds and task checksums. [Trial index](evidence/trials.json)

Batch 17 also achieved five baseline rewards of zero and five oracle rewards of one. Two initial baseline runs timed out. Their isolated retries succeeded. Both attempts are retained in the [batch verification record](evidence/batch-17.json).

## Fixes and tools

Review exposed three failure modes. Long zero-padded durations hit Python's integer string limit, so the duration recipe parses components exactly through Decimal. A nonzero pytest exit previously looked like evidence of a missing feature; the validator now checks the failing attribute and collected cases. Windows checkout conversion broke the oracle patch; Git attributes enforce LF for shell scripts and patches. The Harbor verifier now matches node IDs and withholds a reward for infrastructure failures.

Codex assisted implementation, review, documentation and packaging. Python, Git, pytest 9.0.2, Docker and Harbor 0.25.0 run the pipeline without a hosted model or API key. The recorded agents are Harbor's nop and oracle agents. These trials establish task validity; they do not measure a third-party coding model's ability.
