# Add `click.DurationSeconds`

Let a retry option accept a human-readable delay. Work in Click 8.5.1 at commit `cf19179e8e2fd54c601378cec9e0d21bb12b6fb1`.

## Public API

Expose `click.DurationSeconds()` as a zero-argument Click parameter type. A command
author can use `@click.option("--delay", type=click.DurationSeconds())`.
The option consumes one argument and passes a value of type `int` to the callback.

## Conversion rules

Accept one or more ASCII unsigned integers with units h, m, or s, in strictly descending unit order. Units may be omitted. Add the components in seconds. Units are lowercase. Minutes and seconds may exceed 59. Zero and leading zeroes are valid. Reject bare numbers, signs and whitespace.

Direct calls to the type must support the same string conversions without a command context.
Passing an already converted result through the type again must preserve its value.
An omitted optional value with the default of `None` must reach the callback as `None`.

## Examples

Inputs below represent the contents of a single option argument.

| Input string | Python value received by the callback |
| --- | --- |
| `'1h2m3s'` | `3723` |
| `'02m'` | `120` |
| `'1h5s'` | `3605` |
| `'0s'` | `0` |
| `'90m'` | `5400` |

Invalid inputs include `''`, `'1s2m'`, `'2m1m'`, `'15'`, `'-3s'`, `' 2m'`, `'٣s'`. Direct conversion must raise `click.BadParameter`.
Through the CLI, invalid input must exit with status 2, identify `--delay` in
the diagnostic, and prevent the callback from running. Existing option types
must continue to pass the repository's regression tests.
