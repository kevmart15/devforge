# DevForge

A developer CLI tool that scaffolds project structures in seconds. Stop copy-pasting boilerplate -- let DevForge handle it.

## Preview

![DevForge CLI](assets/screenshot-cli.png)

## Installation

```bash
pip install devforge
```

Or install from source:

```bash
git clone https://github.com/yourusername/devforge
cd devforge
pip install -e .
```

## Usage

```bash
# Scaffold a React + TypeScript app
devforge new react my-app

# Scaffold an Express API
devforge new express my-api

# Scaffold a Flask REST API
devforge new flask my-service

# Scaffold a Python CLI tool
devforge new cli my-tool

# Interactive mode
devforge new

# List available templates
devforge list
```

## Templates

| Template | Stack |
|----------|-------|
| `react`   | React 18 + TypeScript + Vite + Tailwind CSS |
| `express` | Node.js + Express + TypeScript |
| `flask`   | Python 3 + Flask + CORS |
| `cli`     | Python 3 + Click + Rich |

## Development

```bash
pip install -e ".[dev]"
pytest tests/
```

## Tech Stack

- Python 3.8+
- [Click](https://click.palletsprojects.com/) -- CLI framework
- [Rich](https://rich.readthedocs.io/) -- Terminal formatting
