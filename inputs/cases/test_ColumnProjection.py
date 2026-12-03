import pytest

import click
from click.testing import CliRunner


@pytest.fixture
def runner():
    return CliRunner()


@pytest.mark.parametrize(
    ("raw", "expected"),
    [
        ("id,name,-id,id", ["name", "id"]),
        ("id,id", ["id"]),
        ("-x", []),
        ("a1,-a1", []),
        ("-x,first_col", ["first_col"]),
        ("a,b,c,-b", ["a", "c"]),
    ],
)
def test_column_projection_valid(raw, expected):
    param_type = click.ColumnProjection()
    result = param_type(raw)
    assert result == expected
    assert type(result) is list
    assert all(type(item) is str for item in result)
    assert param_type.convert(raw, None, None) == expected
    # Idempotency on already converted result
    assert param_type(result) == expected


def test_column_projection_none():
    param_type = click.ColumnProjection()
    assert param_type(None) is None


@pytest.mark.parametrize(
    "raw",
    [
        "",
        "a,",
        ",a",
        "a,,b",
        "A",
        "-",
        "a, b",
        " a",
        "a ",
        "0x",
        "--x",
        "-A",
        "_col",
    ],
)
def test_column_projection_invalid(raw):
    param_type = click.ColumnProjection()
    with pytest.raises(click.BadParameter):
        param_type(raw)


def test_column_projection_cli(runner):
    seen = []

    @click.command()
    @click.option("--columns", type=click.ColumnProjection())
    def cli(columns):
        seen.append(columns)
        click.echo(f"columns={columns!r}")

    res_valid = runner.invoke(cli, ["--columns", "id,name,-id,id"])
    assert res_valid.exit_code == 0
    assert res_valid.output == "columns=['name', 'id']\n"
    assert seen == [["name", "id"]]

    res_default = runner.invoke(cli, [])
    assert res_default.exit_code == 0
    assert res_default.output == "columns=None\n"
    assert seen == [["name", "id"], None]

    res_invalid = runner.invoke(cli, ["--columns", "a, b"])
    assert res_invalid.exit_code == 2
    assert "--columns" in res_invalid.output
    assert seen == [["name", "id"], None]
