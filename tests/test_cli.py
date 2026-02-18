"""Tests for DevForge CLI."""

import pytest
from click.testing import CliRunner
from pathlib import Path
import tempfile
import os

from devforge.cli import main


@pytest.fixture
def runner():
    return CliRunner()


@pytest.fixture
def temp_dir():
    with tempfile.TemporaryDirectory() as tmpdir:
        yield Path(tmpdir)


def test_version(runner):
    result = runner.invoke(main, ["--version"])
    assert result.exit_code == 0
    assert "1.0.0" in result.output


def test_list_templates(runner):
    result = runner.invoke(main, ["list"])
    assert result.exit_code == 0
    assert "react" in result.output
    assert "express" in result.output
    assert "flask" in result.output
    assert "cli" in result.output


def test_scaffold_react(runner, temp_dir):
    result = runner.invoke(main, ["new", "react", "test-app", "--output", str(temp_dir)])
    assert result.exit_code == 0
    assert (temp_dir / "test-app" / "package.json").exists()
    assert (temp_dir / "test-app" / "src" / "App.tsx").exists()


def test_scaffold_flask(runner, temp_dir):
    result = runner.invoke(main, ["new", "flask", "test-api", "--output", str(temp_dir)])
    assert result.exit_code == 0
    assert (temp_dir / "test-api" / "requirements.txt").exists()
    assert (temp_dir / "test-api" / "run.py").exists()


def test_scaffold_express(runner, temp_dir):
    result = runner.invoke(main, ["new", "express", "test-express", "--output", str(temp_dir)])
    assert result.exit_code == 0
    assert (temp_dir / "test-express" / "package.json").exists()


def test_scaffold_invalid_template(runner):
    result = runner.invoke(main, ["new", "invalid", "test"])
    assert result.exit_code != 0
