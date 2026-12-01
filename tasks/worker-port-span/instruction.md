# Add `click.PortSpan`

Let a worker bind one port or an inclusive port range. Work in Click 8.5.1 at commit `cf19179e8e2fd54c601378cec9e0d21bb12b6fb1`.

## Public API

Expose `click.PortSpan()` as a zero-argument Click parameter type. A command
author can use `@click.option("--ports", type=click.PortSpan())`.
The option consumes one argument and passes a value of type `tuple[int, int]` to the callback.

## Conversion rules

Accept an ASCII decimal port or LOW..HIGH and return a pair (low, high) of integers. For a single port use it for both endpoints. Allow leading zeroes and equal endpoints. Require 1 <= low <= high <= 65535. Reject signs, whitespace and missing endpoints.

Direct calls to the type must support the same string conversions without a command context.
Passing an already converted result through the type again must preserve its value.
An omitted optional value with the default of `None` must reach the callback as `None`.

## Examples

Inputs below represent the contents of a single option argument.

| Input string | Python value received by the callback |
| --- | --- |
| `'443'` | `(443, 443)` |
| `'001..010'` | `(1, 10)` |
| `'65535..65535'` | `(65535, 65535)` |

Invalid inputs include `''`, `'0'`, `'65536'`, `'90..80'`, `'1..'`, `'..2'`, `'１'`, `'+2'`, `'2 ..3'`. Direct conversion must raise `click.BadParameter`.
Through the CLI, invalid input must exit with status 2, identify `--ports` in
the diagnostic, and prevent the callback from running. Existing option types
must continue to pass the repository's regression tests.
