# TraceFlow

**TraceFlow** is a lightweight Python tracing and profiling library designed to help developers observe function execution, capture runtime events, and inspect execution errors.

## Features

- Function execution tracing
- Execution event recording
- Exception tracking
- In-memory event storage
- Lightweight profiling architecture
- JSON and HTML exporters
- Type information support

## Installation

### Install from source

```bash
git clone https://github.com/mehrsam-codes/TraceFlow.git
cd TraceFlow/TraceFlow
python -m pip install .
```

### Development installation

```bash
python -m pip install -e ".[dev]"
```

## Quick Start

```python
from traceflow import TraceFlowConfig, Tracer

config = TraceFlowConfig()
tracer = Tracer(config)

# See the API reference for the supported tracing methods.
```

## Development

Run the test suite:

```bash
python -m pytest
```

Run code quality checks:

```bash
python -m ruff check src tests
```

Build the package:

```bash
python -m build
```

## Documentation

Detailed documentation is available in the `docs/` directory:

- Getting Started
- Architecture
- API Reference

## Project Status

TraceFlow is under active development.

## License

See the LICENSE file for licensing information.
