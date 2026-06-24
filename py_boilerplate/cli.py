"""CLI entry point for py-boilerplate."""

import click
import os
import sys
from pathlib import Path
from rich.console import Console
from rich.tree import Tree
from py_boilerplate.scaffolder import Scaffolder

console = Console()


def _load_defaults():
    """Load defaults from ~/.py-boilerplate.yml if it exists."""
    config_path = Path.home() / ".py-boilerplate.yml"
    if config_path.exists():
        import yaml
        with open(config_path) as f:
            return yaml.safe_load(f) or {}
    return {}


@click.command()
@click.argument("project_name")
@click.option("--template", "-t", default=None, help="Template: cli, library, web-api, data-science, minimal.")
@click.option("--author", "-a", default=None, help="Author name.")
@click.option("--email", "-e", default=None, help="Author email.")
@click.option("--license", "-l", default=None, help="License type (MIT, Apache-2.0, etc).")
@click.option("--python-version", default=None, help="Minimum Python version (e.g., 3.11).")
@click.option("--no-ci", is_flag=True, help="Skip CI/CD configuration.")
@click.option("--no-docs", is_flag=True, help="Skip documentation setup.")
@click.option("--output-dir", "-o", default=".", help="Output directory.")
@click.version_flag(version="0.1.0")
def main(project_name, template, author, email, license, python_version, no_ci, no_docs, output_dir):
    """Instantly scaffold a Python project with best practices."""
    defaults = _load_defaults()

    config = {
        "project_name": project_name,
        "package_name": project_name.replace("-", "_").lower(),
        "template": template or defaults.get("template", "cli"),
        "author": author or defaults.get("author", "Your Name"),
        "email": email or defaults.get("email", "you@example.com"),
        "license": license or defaults.get("license", "MIT"),
        "python_version": python_version or defaults.get("python_version", "3.10"),
        "include_ci": not no_ci and defaults.get("include_ci", True),
        "include_docs": not no_docs and defaults.get("include_docs", True),
    }

    target_dir = Path(output_dir) / project_name

    if target_dir.exists():
        console.print(f"[red]Error:[/red] Directory '{target_dir}' already exists.")
        sys.exit(1)

    try:
        scaffolder = Scaffolder()
        with console.status("[bold green]Scaffolding project..."):
            created_files = scaffolder.create(target_dir, config)

        # Show tree
        tree = Tree(f"📁 [bold]{project_name}[/bold]")
        dirs = {}
        for f in created_files:
            rel = f.relative_to(target_dir)
            parts = rel.parts
            current = tree
            for part in parts[:-1]:
                if part not in dirs:
                    dirs[part] = current.add(f"📁 {part}")
                current = dirs[part]
            current.add(f"📄 {parts[-1]}")

        console.print(tree)
        console.print(f"\n[green]✓[/green] Project [bold]{project_name}[/bold] created successfully!")
        console.print(f"\n  cd {project_name}")
        console.print("  make setup")

    except Exception as e:
        console.print(f"[red]Error:[/red] {e}")
        sys.exit(1)


if __name__ == "__main__":
    main()
