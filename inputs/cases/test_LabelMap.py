import pytest

import click
from click.testing import CliRunner


@pytest.fixture
def runner():
    return CliRunner()


@pytest.mark.parametrize(
    ("raw", "expected"),
    [
        ("env=prod", {"env": "prod"}),
        (" A = 1 , a=x=y", {"A": "1", "a": "x=y"}),
        ("_x2=hello world", {"_x2": "hello world"}),
        ("tier=web,region=us-east-1", {"tier": "web", "region": "us-east-1"}),
    ],
)
def test_label_map_valid(raw, expected):
    param_type = click.LabelMap()
    result = param_type(raw)
    assert result == expected
    assert type(result) is dict
    assert param_type.convert(raw, None, None) == expected
    # Idempotency on already converted result
    assert param_type(result) == expected


def test_label_map_none():
    param_type = click.LabelMap()
    assert param_type(None) is None


@pytest.mark.parametrize(
    "raw",
    [
        "",
        "env",
        "a=1, a =2",
        "a= ",
        "a=",
        "=val",
        "7k=z",
        "a=x,",
        ",a=x",
        "ñ=x",
        "a-b=1",
    ],
)
def test_label_map_invalid(raw):
    param_type = click.LabelMap()
    with pytest.raises(click.BadParameter):
        param_type(raw)


def test_label_map_cli(runner):
    seen = []

    @click.command()
    @click.option("--labels", type=click.LabelMap())
    def cli(labels):
        seen.append(labels)
        click.echo(f"labels={labels!r}")

    res_valid = runner.invoke(cli, ["--labels", " A = 1 , a=x=y"])
    assert res_valid.exit_code == 0
    assert res_valid.output == "labels={'A': '1', 'a': 'x=y'}\n"
    assert seen == [{"A": "1", "a": "x=y"}]

    res_default = runner.invoke(cli, [])
    assert res_default.exit_code == 0
    assert res_default.output == "labels=None\n"
    assert seen == [{"A": "1", "a": "x=y"}, None]

    res_invalid = runner.invoke(cli, ["--labels", "a=1, a =2"])
    assert res_invalid.exit_code == 2
    assert "--labels" in res_invalid.output
    assert seen == [{"A": "1", "a": "x=y"}, None]
