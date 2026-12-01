# Add `click.ColumnProjection`

Let a report command select and exclude named columns in order. Work in Click 8.5.1 at commit `cf19179e8e2fd54c601378cec9e0d21bb12b6fb1`.

## Public API

Expose `click.ColumnProjection()` as a zero-argument Click parameter type. A command
author can use `@click.option("--columns", type=click.ColumnProjection())`.
The option consumes one argument and passes a value of type `list[str]` to the callback.

## Conversion rules

Read a comma-separated edit sequence. A bare name adds it at the end if absent. A minus-prefixed name removes it if present. Adding a removed name appends it again. Return the final list, which can be empty. Names match [a-z][a-z0-9_]*. Reject empty tokens and whitespace.

Direct calls to the type must support the same string conversions without a command context.
Passing an already converted result through the type again must preserve its value.
An omitted optional value with the default of `None` must reach the callback as `None`.

## Examples

Inputs below represent the contents of a single option argument.

| Input string | Python value received by the callback |
| --- | --- |
| `'id,name,-id,id'` | `['name', 'id']` |
| `'id,id'` | `['id']` |
| `'-x'` | `[]` |
| `'a1,-a1'` | `[]` |
| `'-x,first_col'` | `['first_col']` |

Invalid inputs include `''`, `'a,'`, `'A'`, `'-'`, `'a, b'`, `'0x'`, `'--x'`. Direct conversion must raise `click.BadParameter`.
Through the CLI, invalid input must exit with status 2, identify `--columns` in
the diagnostic, and prevent the callback from running. Existing option types
must continue to pass the repository's regression tests.
