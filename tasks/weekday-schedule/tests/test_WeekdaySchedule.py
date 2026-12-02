import pytest

import click
from click.testing import CliRunner


@pytest.fixture
def runner():
    return CliRunner()


@pytest.mark.parametrize(
    ("raw", "expected"),
    [
        ("fri-mon", ["fri", "sat", "sun", "mon"]),
        ("mon-mon", ["mon"]),
        ("wed,mon-wed", ["wed", "mon", "tue"]),
        ("sun", ["sun"]),
        ("mon,tue,mon", ["mon", "tue"]),
        ("mon-sun", ["mon", "tue", "wed", "thu", "fri", "sat", "sun"]),
        ("sat-sun,fri", ["sat", "sun", "fri"]),
    ],
)
def test_weekday_schedule_valid(raw, expected):
    param_type = click.WeekdaySchedule()
    result = param_type(raw)
    assert result == expected
    assert type(result) is list
    assert all(type(item) is str for item in result)
    assert param_type.convert(raw, None, None) == expected
    # Idempotency on already converted result
    assert param_type(result) == expected


def test_weekday_schedule_none():
    param_type = click.WeekdaySchedule()
    assert param_type(None) is None


@pytest.mark.parametrize(
    "raw",
    [
        "",
        "Sun",
        "MON",
        "mon,",
        ",mon",
        "mon,,tue",
        "sat--sun",
        "mon-tue-wed",
        "mon, fri",
        " mon",
        "mon ",
        "xxx",
        "mon-xxx",
    ],
)
def test_weekday_schedule_invalid(raw):
    param_type = click.WeekdaySchedule()
    with pytest.raises(click.BadParameter):
        param_type(raw)


def test_weekday_schedule_cli(runner):
    seen = []

    @click.command()
    @click.option("--days", type=click.WeekdaySchedule())
    def cli(days):
        seen.append(days)
        click.echo(f"days={days!r}")

    res_valid = runner.invoke(cli, ["--days", "fri-mon"])
    assert res_valid.exit_code == 0
    assert res_valid.output == "days=['fri', 'sat', 'sun', 'mon']\n"
    assert seen == [["fri", "sat", "sun", "mon"]]

    res_default = runner.invoke(cli, [])
    assert res_default.exit_code == 0
    assert res_default.output == "days=None\n"
    assert seen == [["fri", "sat", "sun", "mon"], None]

    res_invalid = runner.invoke(cli, ["--days", "sat--sun"])
    assert res_invalid.exit_code == 2
    assert "--days" in res_invalid.output
    assert seen == [["fri", "sat", "sun", "mon"], None]
