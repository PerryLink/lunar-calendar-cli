# Contributing to lunar-calendar-cli

## Project Status

This is a **personal project** currently maintained solely by [PerryLink](https://github.com/PerryLink). While the project is open source under the Apache License 2.0, active external collaboration is not the primary focus at this time. That said, bug reports and thoughtful suggestions are always welcome.

---

## Reporting Issues

If you encounter a bug or have a feature request, please [open an issue](https://github.com/PerryLink/lunar-calendar-cli/issues) and include:

- A clear, descriptive title
- Steps to reproduce the problem
- Expected behavior vs. actual behavior
- Your Python version (`python --version`) and OS
- Any relevant error messages or stack traces

---

## Setting Up a Development Environment

### Prerequisites

- Python 3.10 or higher
- [Poetry](https://python-poetry.org/) for dependency management

### Steps

```bash
# 1. Fork and clone the repository
git clone https://github.com/PerryLink/lunar-calendar-cli.git
cd lunar-calendar-cli

# 2. Install dependencies (including dev tools)
poetry install

# 3. Verify the setup
poetry run lunar
poetry run pytest
```

---

## Code Style

This project follows [PEP 8](https://peps.python.org/pep-0008/) — the official Python style guide.

Key conventions used in this codebase:

- **Formatter**: `black` (line length: 88)
- **Linter**: `flake8`
- Meaningful variable and function names in English
- Docstrings for public functions and classes

Run style checks before submitting:

```bash
# Format code
poetry run black src/ tests/

# Lint
poetry run flake8 src/ tests/
```

---

## Submitting a Pull Request

> Note: Since this is a personal project, PRs should address a specific bug or clearly scoped improvement. Please open an issue first to discuss larger changes.

1. Fork the repository and create a feature branch from `main`:
   ```bash
   git checkout -b fix/your-descriptive-branch-name
   ```

2. Make your changes, keeping commits small and focused.

3. Ensure all tests pass and code style checks are clean:
   ```bash
   poetry run pytest
   poetry run black --check src/ tests/
   poetry run flake8 src/ tests/
   ```

4. Write or update tests to cover your changes.

5. Push your branch and open a Pull Request against `main`.

6. In the PR description, explain **what** you changed and **why**.

---

## Contact

For questions beyond GitHub issues, you can reach the maintainer at **novelnexusai@outlook.com**.
