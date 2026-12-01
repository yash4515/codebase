# Add `click.WeekdaySchedule`

Let a scheduler accept a compact list of run days. Work in Click 8.5.1 at commit `cf19179e8e2fd54c601378cec9e0d21bb12b6fb1`.

## Public API

Expose `click.WeekdaySchedule()` as a zero-argument Click parameter type. A command
author can use `@click.option("--days", type=click.WeekdaySchedule())`.
The option consumes one argument and passes a value of type `list[str]` to the callback.

## Conversion rules

Use lowercase mon,tue,wed,thu,fri,sat,sun. Accept comma-separated single days and inclusive START-END ranges that may wrap past Sunday. Return a list of day strings in first-seen order, suppressing duplicates. Reject empty or unknown tokens and whitespace.

Direct calls to the type must support the same string conversions without a command context.
Passing an already converted result through the type again must preserve its value.
An omitted optional value with the default of `None` must reach the callback as `None`.

## Examples

Inputs below represent the contents of a single option argument.

| Input string | Python value received by the callback |
| --- | --- |
| `'fri-mon'` | `['fri', 'sat', 'sun', 'mon']` |
| `'mon-mon'` | `['mon']` |
| `'wed,mon-wed'` | `['wed', 'mon', 'tue']` |
| `'sun'` | `['sun']` |

Invalid inputs include `''`, `'Sun'`, `'mon,'`, `'sat--sun'`, `'mon, fri'`, `'xxx'`. Direct conversion must raise `click.BadParameter`.
Through the CLI, invalid input must exit with status 2, identify `--days` in
the diagnostic, and prevent the callback from running. Existing option types
must continue to pass the repository's regression tests.
