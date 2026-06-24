# 🐍 Py Boilerplate

[![PyPI version](https://badge.fury.io/py/py-boilerplate.svg)](https://badge.fury.io/py/py-boilerplate)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](https://opensource.org/licenses/MIT)
[![Python 3.8+](https://img.shields.io/badge/python-3.8+-blue.svg)](https://www.python.org/downloads/)
[![Downloads](https://pepy.tech/badge/py-boilerplate)](https://pepy.tech/project/py-boilerplate)

**Instantly scaffold production-ready Python projects with best practices built in.** Stop wasting time on project setup — generate clean, well-structured project templates in seconds.

## ✨ Features

- 🚀 **Instant Scaffolding** — Create a complete Python project in one command
- 📐 **Best Practices Built-in** — Proper package structure, typing, logging, error handling
- 🧪 **Testing Ready** — Pre-configured pytest with fixtures and coverage
- 📦 **PyPI Ready** — setup.py / pyproject.toml configured for publishing
- 🔄 **CI/CD Templates** — GitHub Actions and GitLab CI included
- 📝 **Documentation** — Sphinx/MkDocs setup included
- 🎨 **Multiple Templates** — CLI, library, web API, data science, and more
- ⚡ **Customizable** — Configure defaults with a simple YAML file
- 🧹 **Clean Code** — Black, Ruff, and mypy pre-configured

## 📦 Installation

```bash
pip install py-boilerplate
```

Or with [pipx](https://pipx.pypa.io/) (recommended for CLI tools):

```bash
pipx install py-boilerplate
```

## 🚀 Quick Start

Create a new Python project:

```bash
py-boilerplate my-awesome-project
```

That's it! You'll get a fully structured project:

```
my-awesome-project/
├── my_awesome_project/
│   ├── __init__.py
│   ├── __main__.py
│   ├── cli.py
│   ├── core.py
│   └── config.py
├── tests/
│   ├── __init__.py
│   ├── conftest.py
│   └── test_core.py
├── docs/
├── .github/workflows/ci.yml
├── .gitignore
├── setup.py
├── pyproject.toml
├── README.md
├── LICENSE
├── Makefile
└── CHANGELOG.md
```

## 📖 Usage Examples

### Create a CLI tool

```bash
py-boilerplate my-cli --template cli
```

### Create a library package

```bash
py-boilerplate my-lib --template library
```

### Create a FastAPI web service

```bash
py-boilerplate my-api --template web-api
```

### Create a data science project

```bash
py-boilerplate my-analysis --template data-science
```

### With custom options

```bash
py-boilerplate my-project \
  --template cli \
  --author "Jane Doe" \
  --email "jane@example.com" \
  --license MIT \
  --python-version 3.11 \
  --no-ci
```

## 🎨 Available Templates

| Template | Description | Use Case |
|----------|-------------|----------|
| `cli` | CLI application with Click | Command-line tools |
| `library` | Reusable Python library | PyPI packages |
| `web-api` | FastAPI REST API | Web services |
| `data-science` | Jupyter + data pipeline | Analysis & ML |
| `minimal` | Bare minimum structure | Quick scripts |

## ⚙️ Configuration

Create `~/.py-boilerplate.yml` for persistent defaults:

```yaml
author: "Alan Zhang"
email: "zzc18429155766@gmail.com"
license: "MIT"
python_version: "3.11"
template: "cli"
include_ci: true
include_docs: true
test_framework: "pytest"
formatter: "black"
linter: "ruff"
```

## 🤝 Contributing

Contributions welcome! See [CONTRIBUTING.md](CONTRIBUTING.md) for guidelines.

```bash
git clone https://github.com/zzc18429155766/py-boilerplate
cd py-boilerplate
pip install -e ".[dev]"
pytest
```

## 📄 License

MIT License. See [LICENSE](LICENSE) for details.

---

<p align="center">
  <sub>Pro version available at <a href="https://zzcwhisper4.gumroad.com">https://zzcwhisper4.gumroad.com</a></sub>
</p>
