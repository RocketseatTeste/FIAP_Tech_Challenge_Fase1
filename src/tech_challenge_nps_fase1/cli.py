"""Console script for tech_challenge_nps_fase1."""

import typer
from rich.console import Console

from tech_challenge_nps_fase1 import utils

app = typer.Typer()
console = Console()


@app.command()
def main() -> None:
    """Console script for tech_challenge_nps_fase1."""
    console.print("Replace this message by putting your code into tech_challenge_nps_fase1.cli.main")
    console.print("See Typer documentation at https://typer.tiangolo.com/")
    utils.do_something_useful()


if __name__ == "__main__":
    app()
