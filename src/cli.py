"""hipaa-doc-intake CLI."""

from __future__ import annotations

import json
from pathlib import Path

import click

from .extract import extract_intake_text


@click.group()
def cli() -> None:
    """HIPAA-compliant document intake (LOCAL Qwen only)."""


@cli.command()
@click.argument("text_file", type=click.Path(exists=True, path_type=Path))
@click.option("--out", type=click.Path(path_type=Path), required=True)
def intake(text_file: Path, out: Path) -> None:
    """Extract a patient-intake form's structured fields."""
    text = text_file.read_text(encoding="utf-8")
    form = extract_intake_text(text)
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(json.dumps(form.__dict__, indent=2), encoding="utf-8")
    click.echo(f"wrote {out}")


if __name__ == "__main__":
    cli()
