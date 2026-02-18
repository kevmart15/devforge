"""DevForge CLI - Main entry point."""

from pathlib import Path

import click
from rich.console import Console
from rich.table import Table
from rich.panel import Panel
from rich.text import Text

from . import __version__
from .templates import TEMPLATES
from .utils import success_banner, error, info

console = Console()


def print_header():
    """Print the DevForge header."""
    text = Text()
    text.append("DevForge", style="bold blue")
    text.append(f" v{__version__}", style="dim")
    text.append(" -- Project Scaffolding CLI", style="dim white")
    console.print(Panel(text, border_style="blue", padding=(0, 2)))


@click.group()
@click.version_option(version=__version__, prog_name="devforge")
def main():
    """DevForge -- Scaffold project structures in seconds."""
    pass


@main.command()
@click.argument("template_type", required=False, metavar="TYPE")
@click.argument("project_name", required=False, metavar="NAME")
@click.option("--output", "-o", default=".", help="Output directory (default: current dir)", type=click.Path())
def new(template_type: str, project_name: str, output: str):
    """Scaffold a new project.

    \b
    TYPE: Template type (react, express, flask, cli)
    NAME: Project name

    \b
    Examples:
      devforge new react my-app
      devforge new express my-api
      devforge new flask my-service
      devforge new cli my-tool
    """
    print_header()

    # Interactive mode if args not provided
    if not template_type:
        console.print("\n[bold]Available templates:[/bold]\n")
        for i, (key, tmpl) in enumerate(TEMPLATES.items(), 1):
            console.print(f"  {i}. {tmpl['emoji']}  [bold]{key}[/bold] -- {tmpl['description']}")

        console.print()
        template_type = click.prompt("Select template", type=click.Choice(list(TEMPLATES.keys())))

    if template_type not in TEMPLATES:
        error(f"Unknown template '{template_type}'. Run [bold]devforge list[/bold] to see available templates.")
        raise click.Abort()

    if not project_name:
        project_name = click.prompt("Project name")

    if not project_name or not project_name.strip():
        error("Project name cannot be empty.")
        raise click.Abort()

    project_name = project_name.strip().lower().replace(" ", "-")
    output_path = Path(output).resolve()

    if (output_path / project_name).exists():
        error(f"Directory '{project_name}' already exists in {output_path}")
        raise click.Abort()

    template = TEMPLATES[template_type]
    console.print()

    try:
        template["scaffold"](project_name, output_path)
        success_banner(project_name, f"{template['emoji']} {template_type}", output_path / project_name)

        # Post-scaffold instructions
        console.print("\n[bold]Next steps:[/bold]")
        if template_type == "react":
            console.print(f"  [dim]cd {project_name}[/dim]")
            console.print(f"  [dim]npm install[/dim]")
            console.print(f"  [dim]npm run dev[/dim]")
        elif template_type == "express":
            console.print(f"  [dim]cd {project_name}[/dim]")
            console.print(f"  [dim]npm install[/dim]")
            console.print(f"  [dim]npm run dev[/dim]")
        elif template_type == "flask":
            console.print(f"  [dim]cd {project_name}[/dim]")
            console.print(f"  [dim]pip install -r requirements.txt[/dim]")
            console.print(f"  [dim]python run.py[/dim]")
        elif template_type == "cli":
            console.print(f"  [dim]cd {project_name}[/dim]")
            console.print(f"  [dim]pip install -e .[/dim]")
            console.print(f"  [dim]{project_name} --help[/dim]")
        console.print()

    except Exception as e:
        error(f"Failed to scaffold project: {e}")
        raise click.Abort()


@main.command(name="list")
def list_templates():
    """List all available project templates."""
    print_header()
    console.print()

    table = Table(title="Available Templates", border_style="blue", header_style="bold blue")
    table.add_column("Template", style="bold", width=12)
    table.add_column("Description", style="white")
    table.add_column("Tag", style="dim", width=10)

    for key, tmpl in TEMPLATES.items():
        table.add_row(key, tmpl["description"], tmpl["emoji"])

    console.print(table)
    console.print()
    info("Usage: [bold]devforge new <template> <name>[/bold]")
    console.print()


if __name__ == "__main__":
    main()
