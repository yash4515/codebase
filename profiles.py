"""Declarative inputs to the Click parameter-type factory."""

from dataclasses import dataclass


@dataclass(frozen=True)
class Profile:
    slug: str
    name: str
    option: str
    purpose: str
    grammar: str
    result_type: str
    valid: tuple
    invalid: tuple[str, ...]


PROFILES = (
    Profile("retry-delay", "DurationSeconds", "--delay", "Let a retry option accept a human-readable delay.",
            "Accept one or more ASCII unsigned integers with units h, m, or s, in strictly "
            "descending unit order. Units may be omitted. Add the components in seconds. "
            "Units are lowercase. Minutes and seconds may exceed 59. Zero and leading zeroes are valid. Reject bare numbers, signs and whitespace.",
            "int",
            (("1h2m3s", 3723), ("02m", 120), ("1h5s", 3605), ("0s", 0), ("90m", 5400)),
            ("", "1s2m", "2m1m", "15", "-3s", " 2m", "٣s")),
    Profile("weekday-schedule", "WeekdaySchedule", "--days", "Let a scheduler accept a compact list of run days.",
            "Use lowercase mon,tue,wed,thu,fri,sat,sun. Accept comma-separated single days "
            "and inclusive START-END ranges that may wrap past Sunday. Return a list of "
            "day strings in first-seen order, suppressing duplicates. Reject empty or "
            "unknown tokens and whitespace.",
            "list[str]",
            (("fri-mon", ["fri", "sat", "sun", "mon"]), ("mon-mon", ["mon"]),
             ("wed,mon-wed", ["wed", "mon", "tue"]), ("sun", ["sun"])),
            ("", "Sun", "mon,", "sat--sun", "mon, fri", "xxx")),
    Profile("deployment-labels", "LabelMap", "--labels", "Let a deployment command accept labels as one option value.",
            "Parse comma-separated KEY=VALUE entries into a dict. Strip surrounding whitespace "
            "from each key and value. Keys match [A-Za-z_][A-Za-z0-9_]* and are case-sensitive. "
            "Values are nonempty and may contain equals signs. Reject duplicate keys and malformed entries.",
            "dict[str, str]",
            (("env=prod", {"env": "prod"}), (" A = 1 , a=x=y", {"A": "1", "a": "x=y"}),
             ("_x2=hello world", {"_x2": "hello world"})),
            ("", "env", "a=1, a =2", "a= ", "7k=z", "a=x,", "ñ=x")),
    Profile("worker-port-span", "PortSpan", "--ports", "Let a worker bind one port or an inclusive port range.",
            "Accept an ASCII decimal port or LOW..HIGH and return a pair (low, high) of integers. "
            "For a single port use it for both endpoints. Allow leading zeroes and equal endpoints. "
            "Require 1 <= low <= high <= 65535. Reject signs, whitespace and missing endpoints.",
            "tuple[int, int]",
            (("443", (443, 443)), ("001..010", (1, 10)), ("65535..65535", (65535, 65535))),
            ("", "0", "65536", "90..80", "1..", "..2", "１", "+2", "2 ..3")),
    Profile("report-columns", "ColumnProjection", "--columns", "Let a report command select and exclude named columns in order.",
            "Read a comma-separated edit sequence. A bare name adds it at the end if absent. "
            "A minus-prefixed name removes it if present. Adding a removed name appends it again. "
            "Return the final list, which can be empty. Names match [a-z][a-z0-9_]*. "
            "Reject empty tokens and whitespace.",
            "list[str]",
            (("id,name,-id,id", ["name", "id"]), ("id,id", ["id"]), ("-x", []),
             ("a1,-a1", []), ("-x,first_col", ["first_col"])),
            ("", "a,", "A", "-", "a, b", "0x", "--x")),
)
