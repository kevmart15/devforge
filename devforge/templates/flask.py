"""Flask REST API template."""

from pathlib import Path
from ..utils import write_file, info


def scaffold_flask(name: str, base_path: Path) -> None:
    """Scaffold a Python Flask REST API."""
    root = base_path / name
    safe_name = name.replace("-", "_")
    info(f"Scaffolding Flask API: [bold]{name}[/bold]")

    req = "flask>=3.0.0" + chr(10) + "flask-cors>=4.0.0" + chr(10) + "python-dotenv>=1.0.0" + chr(10)
    write_file(root / "requirements.txt", req)

    env_content = "FLASK_DEBUG=True" + chr(10) + "PORT=5000" + chr(10) + "SECRET_KEY=change-me-in-production" + chr(10)
    write_file(root / ".env", env_content)

    nl = chr(10)
    q = chr(34)

    app_init = nl.join([
        "# Flask application factory",
        "",
        "from flask import Flask",
        "from flask_cors import CORS",
        "",
        "",
        "def create_app() -> Flask:",
        "    app = Flask(__name__)",
        "    CORS(app)",
        "",
        "    from .routes import api_bp",
        f"    app.register_blueprint(api_bp, url_prefix={q}/api{q})",
        "",
        f"    @app.get({q}/health{q})",
        "    def health():",
        f'        return {{"status": "ok", "service": "{name}"}}',
        "",
        "    return app",
        "",
    ])
    write_file(root / f"{safe_name}" / "__init__.py", app_init)

    routes = nl.join([
        "# API routes",
        "",
        "from flask import Blueprint, jsonify",
        "",
        f"api_bp = Blueprint({q}api{q}, __name__)",
        "",
        "",
        f"@api_bp.get({q}/{q})",
        "def index():",
        f'    return jsonify({{"message": "API is running"}})',
        "",
    ])
    write_file(root / f"{safe_name}" / "routes" / "__init__.py", routes)

    run_py = nl.join([
        "# Run the Flask development server",
        "",
        "import os",
        "from dotenv import load_dotenv",
        f"from {safe_name} import create_app",
        "",
        "load_dotenv()",
        "",
        "app = create_app()",
        "",
        f"if __name__ == {q}__main__{q}:",
        f"    port = int(os.getenv({q}PORT{q}, 5000))",
        f"    debug = os.getenv({q}FLASK_DEBUG{q}, {q}True{q}).lower() == {q}true{q}",
        f"    app.run(host={q}0.0.0.0{q}, port=port, debug=debug)",
        "",
    ])
    write_file(root / "run.py", run_py)

    gitignore = "__pycache__/" + nl + "*.pyc" + nl + ".env" + nl + "venv/" + nl + ".venv/" + nl + "*.egg-info/" + nl + "dist/" + nl
    write_file(root / ".gitignore", gitignore)

    win_path = "venv" + chr(92) + chr(92) + "Scripts" + chr(92) + chr(92) + "activate"
    readme = nl.join([
        f"# {name}",
        "",
        "A Python Flask REST API bootstrapped with DevForge.",
        "",
        "## Getting Started",
        "",
        "```bash",
        "python -m venv venv",
        f"source venv/bin/activate  # Windows: {win_path}",
        "pip install -r requirements.txt",
        "python run.py",
        "```",
        "",
        "## Endpoints",
        "",
        "| Method | Path | Description |",
        "|--------|------|-------------|",
        "| GET | /health | Health check |",
        "| GET | /api | API status |",
        "",
    ])
    write_file(root / "README.md", readme)
