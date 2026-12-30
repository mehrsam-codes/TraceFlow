# Contributing to TraceFlow

Thank you for your interest in contributing to TraceFlow.

## Development Setup

Clone the repository and enter the Python project directory:

```bash
git clone https://github.com/mehrsam-codes/TraceFlow.git
cd TraceFlow/TraceFlow
```

Install the project and development dependencies:

```bash
python -m pip install -e ".[dev]"
```

## Making Changes

1. Create a separate branch for your changes.
2. Follow the existing project architecture.
3. Keep changes focused and readable.
4. Add or update tests when changing functionality.
5. Preserve backward compatibility where possible.

## Quality Checks

Run tests:

```bash
python -m pytest
```

Run Ruff:

```bash
python -m ruff check src tests
```

Build the package:

```bash
python -m build
```

## Pull Requests

Before submitting a pull request:

- Ensure all tests pass.
- Ensure Ruff reports no errors.
- Update documentation when necessary.
- Explain the purpose and impact of your changes.

Thank you for helping improve TraceFlow!
