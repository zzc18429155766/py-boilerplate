"""Project scaffolding logic."""

from pathlib import Path
from datetime import datetime
from typing import List, Dict, Any


TEMPLATES = {
    "cli": {
        "description": "CLI application with Click",
        "extra_deps": ["click>=8.0.0", "rich>=13.0.0"],
    },
    "library": {
        "description": "Reusable Python library",
        "extra_deps": [],
    },
    "web-api": {
        "description": "FastAPI REST API",
        "extra_deps": ["fastapi>=0.100.0", "uvicorn>=0.23.0"],
    },
    "data-science": {
        "description": "Data science project",
        "extra_deps": ["pandas>=2.0", "numpy>=1.24", "jupyter>=1.0", "matplotlib>=3.7"],
    },
    "minimal": {
        "description": "Bare minimum structure",
        "extra_deps": [],
    },
}


class Scaffolder:
    """Creates project scaffolding from templates."""

    def create(self, target_dir: Path, config: Dict[str, Any]) -> List[Path]:
        """Create project structure and return list of created files."""
        target_dir.mkdir(parents=True, exist_ok=True)
        created = []

        template = TEMPLATES.get(config["template"], TEMPLATES["cli"])
        pkg = config["package_name"]
        year = datetime.now().year

        # Package directory
        pkg_dir = target_dir / pkg
        pkg_dir.mkdir(exist_ok=True)

        files = {
            # Package files
            pkg_dir / "__init__.py": self._render_init(config),
            pkg_dir / "__main__.py": self._render_main(config),
            pkg_dir / "cli.py": self._render_cli(config),
            pkg_dir / "core.py": self._render_core(config),
            pkg_dir / "config.py": self._render_config(config),

            # Tests
            target_dir / "tests" / "__init__.py": "",
            target_dir / "tests" / "conftest.py": self._render_conftest(config),
            target_dir / "tests" / f"test_{pkg}.py": self._render_test(config),

            # Project files
            target_dir / "setup.py": self._render_setup(config, template),
            target_dir / "pyproject.toml": self._render_pyproject(config),
            target_dir / "README.md": self._render_readme(config),
            target_dir / "LICENSE": self._render_license(config, year),
            target_dir / ".gitignore": self._render_gitignore(),
            target_dir / "Makefile": self._render_makefile(config),
            target_dir / "CHANGELOG.md": "# Changelog\n\n## 0.1.0\n\n- Initial release\n",
        }

        # CI files
        if config.get("include_ci"):
            files[target_dir / ".github" / "workflows" / "ci.yml"] = self._render_ci(config)

        # Docs
        if config.get("include_docs"):
            files[target_dir / "docs" / "index.md"] = f"# {config['project_name']}\n\nDocumentation coming soon.\n"

        for filepath, content in files.items():
            filepath.parent.mkdir(parents=True, exist_ok=True)
            filepath.write_text(content)
            created.append(filepath)

        return created

    def _render_init(self, c):
        return f'"""{c["project_name"]}."""\n\n__version__ = "0.1.0"\n'

    def _render_main(self, c):
        return f'"""Allow running as python -m {c["package_name"]}."""\n\nfrom {c["package_name"]}.cli import main\n\nif __name__ == "__main__":\n    main()\n'

    def _render_cli(self, c):
        if c["template"] == "web-api":
            return '''"""FastAPI application."""

from fastapi import FastAPI

app = FastAPI(title="{name}", version="0.1.0")


@app.get("/")
async def root():
    return {{"message": "Hello, World!"}}


@app.get("/health")
async def health():
    return {{"status": "healthy"}}
'''.format(name=c["project_name"])

        return '''"""CLI entry point."""

import click
from rich.console import Console

console = Console()


@click.command()
@click.version_option(version="0.1.0")
@click.argument("name", default="World")
@click.option("--uppercase", "-u", is_flag=True, help="Uppercase output.")
def main(name, uppercase):
    """{{name}} - A Python CLI tool."""
    greeting = f"Hello, {{name}}!"
    if uppercase:
        greeting = greeting.upper()
    console.print(f"[bold green]{{greeting}}[/bold green]")


if __name__ == "__main__":
    main()
'''.replace("{{name}}", c["project_name"])

    def _render_core(self, c):
        return '''"""Core business logic."""


def process(data: str) -> str:
    """Process input data and return result."""
    return data.strip().upper()


class Processor:
    """Main processor class."""

    def __init__(self, verbose: bool = False):
        self.verbose = verbose
        self._results = []

    def run(self, items: list[str]) -> list[str]:
        """Process a list of items."""
        self._results = [process(item) for item in items]
        if self.verbose:
            for original, result in zip(items, self._results):
                print(f"{{original}} -> {{result}}")
        return self._results

    @property
    def results(self) -> list[str]:
        return self._results.copy()
'''

    def _render_config(self, c):
        return '''"""Configuration management."""

import os
from dataclasses import dataclass, field


@dataclass
class Config:
    """Application configuration."""
    debug: bool = field(default_factory=lambda: os.getenv("DEBUG", "false").lower() == "true")
    verbose: bool = False
    output_format: str = "text"

    @classmethod
    def from_env(cls) -> "Config":
        """Create config from environment variables."""
        return cls(
            debug=os.getenv("DEBUG", "false").lower() == "true",
            verbose=os.getenv("VERBOSE", "false").lower() == "true",
            output_format=os.getenv("OUTPUT_FORMAT", "text"),
        )
'''

    def _render_conftest(self, c):
        return '''"""Pytest configuration and fixtures."""

import pytest


@pytest.fixture
def sample_data():
    return ["hello", "world", "test"]
'''

    def _render_test(self, c):
        return f'''"""Tests for {c["package_name"]}."""

from {c["package_name"]}.core import process, Processor


def test_process():
    assert process("hello") == "HELLO"
    assert process("  world  ") == "WORLD"


def test_processor(sample_data):
    proc = Processor()
    results = proc.run(sample_data)
    assert results == ["HELLO", "WORLD", "TEST"]
    assert proc.results == ["HELLO", "WORLD", "TEST"]
'''

    def _render_setup(self, c, template):
        deps = ["click>=8.0.0", "rich>=13.0.0"] + template.get("extra_deps", [])
        if c["template"] == "minimal":
            deps = []
        deps_str = ",\n        ".join(f'"{d}"' for d in deps)
        return f'''from setuptools import setup, find_packages

with open("README.md", "r", encoding="utf-8") as fh:
    long_description = fh.read()

setup(
    name="{c["project_name"]}",
    version="0.1.0",
    author="{c["author"]}",
    author_email="{c["email"]}",
    description="{c["project_name"]} - A Python project",
    long_description=long_description,
    long_description_content_type="text/markdown",
    packages=find_packages(exclude=["tests"]),
    python_requires=">={c["python_version"]}",
    install_requires=[
        {deps_str},
    ],
    extras_require={{
        "dev": ["pytest>=7.0", "pytest-cov", "black", "ruff"],
    }},
    entry_points={{
        "console_scripts": [
            "{c['project_name'].replace('_', '-')}={c['package_name']}.cli:main",
        ],
    }},
)
'''

    def _render_pyproject(self, c):
        return f'''[build-system]
requires = ["setuptools>=68.0", "wheel"]
build-backend = "setuptools.backends._legacy:_Backend"

[tool.black]
line-length = 100
target-version = ["py3{c['python_version'].split('.')[1]}"]

[tool.ruff]
line-length = 100
target-version = "py3{c['python_version'].split('.')[1]}"

[tool.ruff.lint]
select = ["E", "F", "I", "N", "W", "UP"]

[tool.pytest.ini_options]
testpaths = ["tests"]
addopts = "-v --tb=short"
'''

    def _render_readme(self, c):
        return f'''# {c["project_name"]}

A Python project.

## Installation

```bash
pip install {c["project_name"]}
```

## Usage

```bash
{c["project_name"].replace('_', '-')} --help
```

## Development

```bash
git clone https://github.com/zzc18429155766/{c["project_name"]}
cd {c["project_name"]}
make setup
make test
```

## License

{c["license"]}
'''

    def _render_license(self, c, year):
        if c["license"] == "MIT":
            return f'''MIT License

Copyright (c) {year} {c["author"]}

Permission is hereby granted, free of charge, to any person obtaining a copy
of this software and associated documentation files (the "Software"), to deal
in the Software without restriction, including without limitation the rights
to use, copy, modify, merge, publish, distribute, sublicense, and/or sell
copies of the Software, and to permit persons to whom the Software is
furnished to do so, subject to the following conditions:

The above copyright notice and this permission notice shall be included in all
copies or substantial portions of the Software.

THE SOFTWARE IS PROVIDED "AS IS", WITHOUT WARRANTY OF ANY KIND, EXPRESS OR
IMPLIED, INCLUDING BUT NOT LIMITED TO THE WARRANTIES OF MERCHANTABILITY,
FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT. IN NO EVENT SHALL THE
AUTHORS OR COPYRIGHT HOLDERS BE LIABLE FOR ANY CLAIM, DAMAGES OR OTHER
LIABILITY, WHETHER IN AN ACTION OF CONTRACT, TORT OR OTHERWISE, ARISING FROM,
OUT OF OR IN CONNECTION WITH THE SOFTWARE OR THE USE OR OTHER DEALINGS IN THE
SOFTWARE.
'''
        return f"# {c['license']} License\n\nSee license text for details.\n"

    def _render_gitignore(self):
        return """__pycache__/
*.py[cod]
*.egg-info/
dist/
build/
.venv/
venv/
.pytest_cache/
.coverage
htmlcov/
.env
.DS_Store
*.swp
"""

    def _render_makefile(self, c):
        return f'''.PHONY: setup test lint format clean

setup:
\tpython -m venv .venv
\t.venv/bin/pip install -e ".[dev]"

test:
\t.venv/bin/pytest

lint:
\t.venv/bin/ruff check .

format:
\t.venv/bin/black .
\t.venv/bin/ruff check --fix .

clean:
\trm -rf dist/ build/ *.egg-info .pytest_cache .coverage htmlcov
'''

    def _render_ci(self, c):
        return f'''name: CI

on:
  push:
    branches: [main]
  pull_request:
    branches: [main]

jobs:
  test:
    runs-on: ubuntu-latest
    strategy:
      matrix:
        python-version: ["3.{c['python_version'].split('.')[1]}", "3.12"]

    steps:
      - uses: actions/checkout@v4
      - name: Set up Python
        uses: actions/setup-python@v5
        with:
          python-version: ${{{{ matrix.python-version }}}}
      - name: Install dependencies
        run: pip install -e ".[dev]"
      - name: Lint
        run: ruff check .
      - name: Test
        run: pytest --cov={c["package_name"]}
'''
