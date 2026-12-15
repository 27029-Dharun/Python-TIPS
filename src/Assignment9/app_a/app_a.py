"""Console application requiring Click 7.0."""

import click


@click.command()
@click.option("--name", default="Guest")
def greet(name: str) -> None:
    """Greet a user."""
    click.echo(f"App_A: Hello {name}")


if __name__ == "__main__":
    greet()
