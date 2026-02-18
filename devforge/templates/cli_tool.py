"""Python CLI tool template."""

from pathlib import Path
from ..utils import write_file, info


def scaffold_cli(name: str, base_path: Path) -> None:
    """Scaffold a Python CLI tool."""
    root = base_path / name
    safe_name = name.replace("-", "_")
    info(f"Scaffolding CLI tool: [bold]{name}[/bold]")

    write_file(root / "pyproject.toml", f'''[build-system]
requires = ["setuptools>=61.0"]
build-backend = "setuptools.build_meta"

[project]
name = "{name}"
version = "0.1.0"
description = "A CLI tool"
requires-python = ">=3.8"
dependencies = [
    "click>=8.0.0",
    "rich>=13.0.0",
]

[project.scripts]
{name} = "{safe_name}.cli:main"
''')

    write_file(root / f"{safe_name}" / "__init__.py", f'''"""{name} CLI tool."""

__version__ = "0.1.0"
''')

    write_file(root / f"{safe_name}" / "cli.py", f'''"""CLI entry point for {name}."""

import click
from rich.console import Console

console = Console()


@click.group()
@click.version_option(version="0.1.0")
def main():
    """{name} - your CLI tool description here."""
    pass


@main.command()
@click.argument("name")
def hello(name: str):
    """Say hello to NAME."""
    console.print(f"[bold green]Hello, {{name}}![/bold green]")


if __name__ == "__main__":
    main()
''')

    write_file(root / ".gitignore", '''__pycache__/
*.pyc
.env
venv/
.venv/
*.egg-info/
dist/
''')

    write_file(root / "README.md", f'''# {name}

A Python CLI tool bootstrapped with DevForge.

## Getting Started

```bash
pip install -e .
{name} --help
```
''')
