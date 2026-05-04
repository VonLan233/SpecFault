# Contributing to SpecFault

Thank you for your interest in contributing! This document outlines the process for contributing to SpecFault.

## Development Setup

```bash
git clone https://github.com/yourname/specfault.git
cd specfault
python -m venv .venv
source .venv/bin/activate  # On Windows: .venv\Scripts\activate
pip install -e ".[dev]"
```

## Running Tests

```bash
pytest
```

## Code Style

We use `black` and `ruff` for formatting and linting:

```bash
black src/ tests/
ruff check src/ tests/
```

## Adding New Fault Types

To add a new fault type:

1. Create a new file in `src/fault_injector/`
2. Inherit from `FaultInjector`
3. Implement `fault_type` property and `inject()` method
4. Register it in `src/runner.py`'s `FAULT_INJECTORS` dict
5. Add tests in `tests/`

## Adding New Tasks

Add tasks to `src/tasks/dataset.py` following the existing `Task` model structure.

## Pull Request Process

1. Fork the repository
2. Create a feature branch
3. Make your changes
4. Run tests and linting
5. Commit with clear messages
6. Push to your fork
7. Open a Pull Request
