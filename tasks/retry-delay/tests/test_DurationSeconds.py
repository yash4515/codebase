import pytest

import click
from click.testing import CliRunner


@pytest.fixture
def runner():
    return CliRunner()


@pytest.mark.parametrize(
    ("raw", "expected"),
    [
        ("1h2m3s", 3723),
        ("02m", 120),
        ("1h5s", 3605),
        ("0s", 0),
        ("90m", 5400),
        ("0h", 0),
        ("00m", 0),
        ("1h", 3600),
        ("1h2m", 3720),
        ("2m3s", 123),
        ("120s", 120),
        ("00h00m00s", 0),
        ("1h90m100s", 9100),
        pytest.param("0" * 4500 + "1s", 1, id="long-leading-zeroes"),
        pytest.param("1" + "0" * 4500 + "m", 60 * 10**4500, id="long-minute-count"),
    ],
)
def test_duration_seconds_valid(raw, expected):
    param_type = click.DurationSeconds()
    result = param_type(raw)
    assert result == expected
    assert type(result) is int
    assert param_type.convert(raw, None, None) == expected
    # Idempotency on already converted result
    assert param_type(result) == expected


def test_duration_seconds_none():
    param_type = click.DurationSeconds()
    assert param_type(None) is None


@pytest.mark.parametrize(
    "raw",
    [
        "",
        "1s2m",
        "2m1m",
        "1h1h",
        "2m1h",
        "3s1h",
        "15",
        "0",
        "1h2",
        "-3s",
        "+3s",
        "1h-2m",
        " 2m",
        "2m ",
        "1h 2m",
        "2m\n",
        "1H",
        "2M",
        "3S",
        "٣s",
        "h",
        "m",
        "s",
        "1.5h",
        "1_0s",
    ],
)
def test_duration_seconds_invalid(raw):
    param_type = click.DurationSeconds()
    with pytest.raises(click.BadParameter):
        param_type(raw)


def test_duration_seconds_cli(runner):
    seen = []

    @click.command()
    @click.option("--delay", type=click.DurationSeconds())
    def cli(delay):
        seen.append(delay)
        click.echo(f"delay={delay!r}")

    res_valid = runner.invoke(cli, ["--delay", "1h2m3s"])
    assert res_valid.exit_code == 0
    assert res_valid.output == "delay=3723\n"
    assert seen == [3723]
    assert type(seen[-1]) is int

    res_default = runner.invoke(cli, [])
    assert res_default.exit_code == 0
    assert res_default.output == "delay=None\n"
    assert seen == [3723, None]

    res_invalid = runner.invoke(cli, ["--delay", "1s2m"])
    assert res_invalid.exit_code == 2
    assert "--delay" in res_invalid.output
    assert seen == [3723, None]
