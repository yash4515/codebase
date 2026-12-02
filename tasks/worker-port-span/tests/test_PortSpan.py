import pytest

import click
from click.testing import CliRunner


@pytest.fixture
def runner():
    return CliRunner()


@pytest.mark.parametrize(
    ("raw", "expected"),
    [
        ("443", (443, 443)),
        ("001..010", (1, 10)),
        ("65535..65535", (65535, 65535)),
        ("1", (1, 1)),
        ("8000..8080", (8000, 8080)),
    ],
)
def test_port_span_valid(raw, expected):
    param_type = click.PortSpan()
    result = param_type(raw)
    assert result == expected
    assert type(result) is tuple
    assert len(result) == 2
    assert all(type(p) is int for p in result)
    assert param_type.convert(raw, None, None) == expected
    # Idempotency on already converted result
    assert param_type(result) == expected


def test_port_span_none():
    param_type = click.PortSpan()
    assert param_type(None) is None


@pytest.mark.parametrize(
    "raw",
    [
        "",
        "0",
        "0..10",
        "65536",
        "1..65536",
        "90..80",
        "1..",
        "..2",
        "1..2..3",
        "１",
        "+2",
        "-2",
        "2 ..3",
        " 443",
        "443 ",
        "abc",
    ],
)
def test_port_span_invalid(raw):
    param_type = click.PortSpan()
    with pytest.raises(click.BadParameter):
        param_type(raw)


def test_port_span_cli(runner):
    seen = []

    @click.command()
    @click.option("--ports", type=click.PortSpan())
    def cli(ports):
        seen.append(ports)
        click.echo(f"ports={ports!r}")

    res_valid = runner.invoke(cli, ["--ports", "001..010"])
    assert res_valid.exit_code == 0
    assert res_valid.output == "ports=(1, 10)\n"
    assert seen == [(1, 10)]

    res_default = runner.invoke(cli, [])
    assert res_default.exit_code == 0
    assert res_default.output == "ports=None\n"
    assert seen == [(1, 10), None]

    res_invalid = runner.invoke(cli, ["--ports", "90..80"])
    assert res_invalid.exit_code == 2
    assert "--ports" in res_invalid.output
    assert seen == [(1, 10), None]
