"""Utility functions for DevForge."""

import os
from pathlib import Path
from rich.console import Console
from rich.panel import Panel
from rich.text import Text

console = Console(highlight=False)


def write_file(path: Path, content: str) -> None:
    """Write content to a file, creating parent dirs as needed."""
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(content, encoding="utf-8")
    console.print(f"  [green]OK[/green] Created [dim]{path}[/dim]")


def create_dir(path: Path) -> None:
    """Create a directory."""
    path.mkdir(parents=True, exist_ok=True)


def success_banner(project_name: str, project_type: str, path: Path) -> None:
    """Print a success banner after scaffolding."""
    text = Text()
    text.append("\n  Project scaffolded successfully!\n\n", style="bold green")
    text.append("  Name:  ", style="dim")
    text.append(f"{project_name}\n", style="bold white")
    text.append("  Type:  ", style="dim")
    text.append(f"{project_type}\n", style="bold white")
    text.append("  Path:  ", style="dim")
    text.append(f"{path}\n", style="bold white")

    console.print(Panel(text, title="[bold blue]DevForge[/bold blue]", border_style="blue"))


def error(msg: str) -> None:
    """Print an error message."""
    console.print(f"[bold red]Error:[/bold red] {msg}")


def info(msg: str) -> None:
    """Print an info message."""
    console.print(f"[bold blue]>[/bold blue] {msg}")
