"""Console application requiring Click 8.0."""

import click
from click.core import ParameterSource


@click.command()
@click.option("--name", default="Guest")
@click.pass_context
def greet(ctx: click.Context, name: str) -> None:
    """Greet a user and identify the parameter source."""
    source = ctx.get_parameter_source("name")

    if source == ParameterSource.COMMANDLINE:
        click.echo("Source: Command line")
    elif source == ParameterSource.DEFAULT:
        click.echo("Source: Default value")

    click.echo(f"App_B: Hello {name}")


if __name__ == "__main__":
    greet()
