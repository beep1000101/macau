# Project Instructions

## Python

- Use Python 3.14, as specified by `.python-version`.
- Keep the `src` layout and use imports from the `game`, `agents`, and `core` packages.
- Use Ruff for linting and formatting.
- Add type annotations to public functions, methods, and attributes.

## Docstrings

- Use NumPy-style docstrings for public classes, functions, and methods.
- Use sections such as `Parameters`, `Returns`, `Raises`, and `Attributes` where they add useful information.
- Keep docstrings accurate and describe observable behavior rather than implementation details.

## Architecture

- Keep generic infrastructure in `core` and game-specific behavior in `game`.
- Keep decision-making implementations in `agents` and make them compatible with the `Brain` protocol.
- Keep game orchestration separate from player state and brain implementations.
