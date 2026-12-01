# Add `click.LabelMap`

Let a deployment command accept labels as one option value. Work in Click 8.5.1 at commit `cf19179e8e2fd54c601378cec9e0d21bb12b6fb1`.

## Public API

Expose `click.LabelMap()` as a zero-argument Click parameter type. A command
author can use `@click.option("--labels", type=click.LabelMap())`.
The option consumes one argument and passes a value of type `dict[str, str]` to the callback.

## Conversion rules

Parse comma-separated KEY=VALUE entries into a dict. Strip surrounding whitespace from each key and value. Keys match [A-Za-z_][A-Za-z0-9_]* and are case-sensitive. Values are nonempty and may contain equals signs. Reject duplicate keys and malformed entries.

Direct calls to the type must support the same string conversions without a command context.
Passing an already converted result through the type again must preserve its value.
An omitted optional value with the default of `None` must reach the callback as `None`.

## Examples

Inputs below represent the contents of a single option argument.

| Input string | Python value received by the callback |
| --- | --- |
| `'env=prod'` | `{'env': 'prod'}` |
| `' A = 1 , a=x=y'` | `{'A': '1', 'a': 'x=y'}` |
| `'_x2=hello world'` | `{'_x2': 'hello world'}` |

Invalid inputs include `''`, `'env'`, `'a=1, a =2'`, `'a= '`, `'7k=z'`, `'a=x,'`, `'ñ=x'`. Direct conversion must raise `click.BadParameter`.
Through the CLI, invalid input must exit with status 2, identify `--labels` in
the diagnostic, and prevent the callback from running. Existing option types
must continue to pass the repository's regression tests.
