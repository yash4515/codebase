"""Compile optional behavior rules into requirements, reference code, and test vectors."""

from dataclasses import dataclass
from hashlib import sha256
from textwrap import indent

from profiles import Profile


@dataclass(frozen=True)
class Rule:
    flag: str
    requirement: str
    expression: str
    examples: tuple

    def implementation(self, recipe: str) -> str:
        base = recipe.replace("    def convert(", "    def _parse(", 1)
        return base.rstrip() + f"""

    def __init__(self, *, {self.flag}=False):
        self.{self.flag} = {self.flag}

    def convert(self, value, param, ctx):
        result = self._parse(value, param, ctx)
        if not self.{self.flag}:
            return result
""" + indent(self.expression, "        ") + "\n"

    def tests(self, profile: Profile) -> str:
        return f'''

@pytest.mark.parametrize(("raw", "expected"), {self.examples!r})
def test_generated_policy(raw, expected):
    policy = click.{profile.name}({self.flag}=True)
    assert policy(raw) == expected
    assert policy(expected) == expected

    @click.command()
    @click.option("{profile.option}", type=policy)
    def command({profile.option[2:]}):
        return {profile.option[2:]}

    result = CliRunner().invoke(command, ["{profile.option}", raw], standalone_mode=False)
    assert result.exit_code == 0, result.exception
    assert result.return_value == expected
'''


def make_rule(profile: Profile, batch: int) -> Rule:
    key = int.from_bytes(sha256(f"{profile.slug}/{batch}".encode()).digest()[:4], "big")
    if profile.slug == "retry-delay":
        step = 2 + key % 299
        return Rule("round_up", f"Round the duration up to the nearest multiple of {step} seconds.",
                    f"return ((result + {step - 1}) // {step}) * {step}",
                    (("0s", 0), (f"{step}s", step), (f"{step + 1}s", 2 * step)))
    if profile.slug == "weekday-schedule":
        days = ("mon", "tue", "wed", "thu", "fri", "sat", "sun")
        excluded = days[key % 7]
        return Rule("skip_maintenance", f"Remove {excluded} from the expanded schedule, preserving order.",
                    f"return [day for day in result if day != {excluded!r}]",
                    ((excluded, []), ("mon-sun", [day for day in days if day != excluded])))
    if profile.slug == "deployment-labels":
        default = f"pool_{key % 10000}"
        return Rule("apply_defaults", f"Supply pool={default} when the caller omits pool. Preserve explicit values.",
                    f'return {{"pool": {default!r}, **result}}',
                    (("env=ci", {"env": "ci", "pool": default}), ("pool=custom", {"pool": "custom"})))
    if profile.slug == "worker-port-span":
        width = 2 + key % 99
        return Rule("reserve_block", f"Extend short spans upward to at least {width} ports, capping the upper endpoint at 65535. Keep longer spans intact.",
                    f"low, high = result\nreturn low, max(high, min(65535, low + {width - 1}))",
                    (("1", (1, width)), ("65534", (65534, 65535)), ("1..500", (1, 500))))
    if profile.slug == "report-columns":
        name = f"key_{key % 10000}"
        return Rule("pin_key", f"Place {name} first in the final projection, exactly once, even if removed by an edit.",
                    f"return [{name!r}] + [column for column in result if column != {name!r}]",
                    (("id,name", [name, "id", "name"]), (f"id,{name},-{name}", [name, "id"])))
    raise ValueError(f"No rule family for {profile.slug}")
