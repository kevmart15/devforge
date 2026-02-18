"""DevForge project templates."""

from .react import scaffold_react
from .express import scaffold_express
from .flask import scaffold_flask
from .cli_tool import scaffold_cli

TEMPLATES = {
    "react": {
        "description": "React + TypeScript + Vite + Tailwind CSS",
        "scaffold": scaffold_react,
        "emoji": "React",
    },
    "express": {
        "description": "Node.js + Express + TypeScript REST API",
        "scaffold": scaffold_express,
        "emoji": "Express",
    },
    "flask": {
        "description": "Python Flask REST API with blueprints",
        "scaffold": scaffold_flask,
        "emoji": "Flask",
    },
    "cli": {
        "description": "Python CLI tool with Click and Rich",
        "scaffold": scaffold_cli,
        "emoji": "CLI",
    },
}

__all__ = ["TEMPLATES", "scaffold_react", "scaffold_express", "scaffold_flask", "scaffold_cli"]
