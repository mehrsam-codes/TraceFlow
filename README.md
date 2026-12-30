<div align="center">

# TraceFlow

### Python Execution Tracing & Performance Analysis

[![Python](https://img.shields.io/badge/Python-3.11%2B-3776AB?style=for-the-badge&logo=python&logoColor=white)](https://www.python.org/)
[![License: MIT](https://img.shields.io/badge/License-MIT-22C55E?style=for-the-badge)](LICENSE)
[![Status: In Development](https://img.shields.io/badge/Status-In%20Development-F59E0B?style=for-the-badge)](https://github.com/mehrsam-codes/TraceFlow)

**Make Python execution easier to observe, understand, and analyze.**

An open-source Python project focused on function tracing, execution timing, and structured event collection.

</div>

---

## Overview

**TraceFlow** is a Python library being developed to help developers understand what happens while their applications run. It provides a foundation for tracing function execution, measuring execution duration, and recording information about failures.

The project is designed around a modular architecture, with separate components for tracing, event storage, profiling, analysis, and exporting. The long-term goal is to grow this foundation into a lightweight and extensible toolkit for inspecting application behavior and performance.

> **Development status:** TraceFlow is actively under development. Its public API and internal architecture may change. This README distinguishes functionality available in the current development code from planned capabilities.

## Current Development Features

The current codebase includes the following foundational functionality:

- **Decorator-based function tracing** — wrap a function to record its execution.
- **Execution timing** — measure duration using a high-resolution performance counter.
- **Structured execution events** — represent execution information with an event model.
- **Execution status** — distinguish successful executions from errors.
- **Exception type capture** — record the exception class name when a traced function fails.
- **Optional exception messages** — control message capture through configuration.
- **In-memory event storage** — retain execution events in memory.
- **Configurable event limits** — optionally limit how many events are retained.
- **Automated tests** — test configuration, event models, and tracing behavior.

These are foundational components; they should not be interpreted as a completed, stable public API.

## Planned Capabilities

The following areas are part of the project's intended direction and may not yet be implemented:

- Advanced performance profiling and statistics
- Execution analysis and slow-function identification
- JSON and HTML report exporters
- Asynchronous function tracing
- Additional storage backends
- A stable, user-friendly public API
- Expanded documentation and examples

## Project Architecture

The Python package is located in the inner `TraceFlow/` directory of this repository. Its source code uses a `src` layout.

```text
TraceFlow/                       # Git repository root
├── .github/
├── TraceFlow/                   # Python project root
│   ├── src/
│   │   └── traceflow/
│   │       ├── analysis/
│   │       ├── exporters/
│   │       ├── profiling/
│   │       ├── storage/
│   │       ├── tracing/
│   │       ├── config.py
│   │       ├── core.py
│   │       ├── events.py
│   │       ├── exceptions.py
│   │       └── __init__.py
│   ├── tests/
│   ├── pyproject.toml
│   └── README.md                # Developer guide
├── .gitignore
├── LICENSE
└── README.md                    # Project overview (this file)
```

### Component Responsibilities

| Component | Responsibility |
|---|---|
| `config.py` | TraceFlow configuration and validation |
| `events.py` | Structured execution event model |
| `tracing/` | Function execution tracing |
| `storage/` | Storage of recorded execution events |
| `profiling/` | Planned profiling functionality |
| `analysis/` | Planned execution data analysis |
| `exporters/` | Planned report export functionality |
| `core.py` | Intended central library interface |
| `exceptions.py` | Library-specific exception definitions |

Some modules are placeholders or remain under development. Their presence in the directory tree does not mean the corresponding functionality is complete.

## Installation

TraceFlow is not currently published on PyPI.

Clone the repository:

```bash
git clone https://github.com/mehrsam-codes/TraceFlow.git
cd TraceFlow/TraceFlow
```

### Development Environment

Create a virtual environment:

```bash
python -m venv .venv
```

Activate it on Windows PowerShell:

```powershell
.\.venv\Scripts\Activate.ps1
```

Or on macOS/Linux:

```bash
source .venv/bin/activate
```

Install the package in editable mode:

```bash
python -m pip install -e .
```

Install the development tools:

```bash
python -m pip install pytest ruff build
```

## Development Usage

The current development components can be used directly. The following example demonstrates the tracing and in-memory storage layer; it is not a promise of a finalized public API.

```python
from traceflow.config import TraceFlowConfig
from traceflow.storage.memory import MemoryStorage
from traceflow.tracing.tracer import Tracer

config = TraceFlowConfig(
    enabled=True,
    capture_exception_message=True,
    max_events=100,
)

storage = MemoryStorage(config)
tracer = Tracer(config, storage)


@tracer.trace
def calculate():
    return sum(range(1_000_000))


result = calculate()

for event in storage.get_events():
    print("Function:", event.function_name)
    print("Status:", event.status)
    print("Duration (ns):", event.duration_ns)
```

The API may change while the core components and public interface are being developed.

## Testing

Run the test suite from the inner Python project directory (`TraceFlow/`):

```bash
python -m pytest -v
```

## Code Quality

Run Ruff against the source code and tests:

```bash
python -m ruff check src tests
```

Apply safe automatic fixes:

```bash
python -m ruff check src tests --fix
```

Review the resulting changes before committing them.

## Build

Build the source distribution and wheel:

```bash
python -m build
```

Build artifacts are created in the `dist/` directory. These commands should be run from the inner Python project directory.

## Development Roadmap

The roadmap is a high-level view of the project's direction. Checkmarks indicate foundational work already present in the development code, not necessarily a finished or stable release feature.

### Foundation

- [x] Initial repository and package structure
- [x] Python package configuration
- [x] Configuration model and validation
- [x] Execution event model
- [x] Initial function tracing implementation
- [x] In-memory event storage
- [x] Basic exception tracking
- [x] Initial automated tests

### Core Functionality

- [ ] Stable public API
- [ ] Expanded tracing capabilities
- [ ] Advanced performance profiling
- [ ] Execution analysis and statistics
- [ ] Broader exception-handling coverage

### Reporting and Integrations

- [ ] JSON exporter
- [ ] HTML exporter
- [ ] Additional storage backends
- [ ] Asynchronous function support

### Release

- [ ] Complete user and developer documentation
- [ ] Expanded test coverage
- [ ] Initial stable release
- [ ] PyPI publication

## AI-Assisted Development

AI tools may be used during TraceFlow development to support:

- Brainstorming and project planning
- Exploring software architecture
- Discussing implementation approaches
- Code suggestions and debugging
- Documentation and technical review

The project maintainer is responsible for reviewing, understanding, testing, and maintaining the code. AI assistance is part of the development workflow; it does not replace engineering judgment or responsibility.

## Contributing

Bug reports, ideas, and constructive suggestions are welcome. Contribution instructions may evolve as the project matures.

Before proposing changes, please:

1. Check existing issues and discussions.
2. Keep changes focused and consistent with the project's architecture.
3. Add or update tests when behavior changes.
4. Run the test suite and Ruff checks.

## License

TraceFlow is licensed under the MIT License. See the [LICENSE](LICENSE) file for details.

## Author

**Mehrsam Mirshekar**

- GitHub: [@mehrsam-codes](https://github.com/mehrsam-codes)
- Repository: [mehrsam-codes/TraceFlow](https://github.com/mehrsam-codes/TraceFlow)

---

<div align="center">

*Built with Python, curiosity, and AI-assisted development.*

</div>
