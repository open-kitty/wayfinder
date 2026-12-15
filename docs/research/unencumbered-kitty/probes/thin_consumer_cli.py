"""EXPERIMENT: the whole replacement `spec-kitty charter` surface (was 12k lines)."""
from __future__ import annotations

import json
from pathlib import Path

import typer

from specify_cli.governance import Charter, GovernanceUnavailable

app = typer.Typer(help="Consume the project's governance from its Charter service.", no_args_is_help=True)


def _ask(fn):  # noqa: ANN001, ANN202
    try:
        return fn(Charter.for_project(Path.cwd()))
    except GovernanceUnavailable as exc:
        typer.echo(json.dumps({"error": "GOVERNANCE_UNAVAILABLE", "detail": str(exc)}))
        raise typer.Exit(2) from exc


@app.command()
def context(action: str = typer.Option(..., "--action"), mission_type: str = typer.Option("software-dev", "--mission-type"),
            json_output: bool = typer.Option(False, "--json")) -> None:
    """What applies to ACTION, and the reference it was resolved under."""
    typer.echo(json.dumps(_ask(lambda c: c.action_context(mission_type, action)), indent=None if json_output else 2))


@app.command()
def prompt(action: str = typer.Option(..., "--action"), mission_type: str = typer.Option("software-dev", "--mission-type")) -> None:
    """The rendered step prompt for ACTION."""
    typer.echo(_ask(lambda c: c.action_prompt(mission_type, action))["prompt"])


@app.command()
def profile(action: str = typer.Option(..., "--action"), mission_type: str = typer.Option("software-dev", "--mission-type")) -> None:
    """Which agent profile to adopt for ACTION."""
    typer.echo(json.dumps(_ask(lambda c: c.profile_selection(mission_type, action))))
