# Contributing to ICAR 2025 Tutorial

Thank you for your interest in contributing to the ICAR 2025 Workshop project! This document provides guidelines and instructions for contributing.

## Table of Contents

- [Code of Conduct](#code-of-conduct)
- [Getting Started](#getting-started)
- [Development Setup](#development-setup)
- [Making Changes](#making-changes)
- [Code Style and Standards](#code-style-and-standards)
- [Testing](#testing)
- [Submitting Changes](#submitting-changes)
- [Project Structure](#project-structure)

## Code of Conduct

Please be respectful and considerate of others when contributing to this project. We aim to maintain a welcoming and inclusive community.

## Getting Started

1. Fork the repository on GitHub
2. Clone your fork locally:
   ```bash
   git clone https://github.com/YOUR_USERNAME/icar_2025_tutorial.git
   cd icar_2025_tutorial
   ```
3. Add the upstream repository:
   ```bash
   git remote add upstream https://github.com/ekumenlabs/icar_2025_tutorial.git
   ```

## Development Setup

### Prerequisites

- Docker and Docker Compose
- Nvidia Container Toolkit
- Python 3.10 or higher
- Git

### Initial Setup

1. Source the workspace:
   ```bash
   source setup.bash
   ```

2. Build the Docker image:
   ```bash
   icar_sim build
   ```

3. Install pre-commit hooks:
   ```bash
   pip install pre-commit
   pre-commit install
   ```

## Making Changes

### Creating a Branch

Create a new branch for your changes:

```bash
git checkout -b feature/your-feature-name
# or
git checkout -b fix/your-bug-fix
```

Use descriptive branch names:
- `feature/` for new features
- `fix/` for bug fixes
- `docs/` for documentation changes
- `refactor/` for code refactoring

### Commit Messages

Write clear and meaningful commit messages:

- Use the present tense ("Add feature" not "Added feature")
- Use the imperative mood ("Move cursor to..." not "Moves cursor to...")
- Limit the first line to 72 characters or less
- Reference issues and pull requests when relevant

Example:
```
Add props randomizer for scene generation

- Implement PropsRandomizer class
- Add scatter_2d functionality
- Include configuration support

Fixes #123
```

## Code Style and Standards

This project uses several tools to maintain code quality:

### Pre-commit Hooks

All commits must pass pre-commit checks. The hooks will automatically run before each commit.

To manually run all checks:
```bash
pre-commit run --all-files
```

### Python Code Style

- **Ruff**: For linting and code formatting
- **MyPy**: For type checking
- **Python 3.10+**: Use modern Python features

#### Key Requirements

1. **Type Hints**: All functions must have type annotations
   ```python
   def my_function(arg: str, count: int = 0) -> bool:
       """Function docstring."""
       return True
   ```

2. **Docstrings**: All public classes, methods, and functions must have docstrings
   ```python
   def example_function(param: str) -> int:
       """Brief description of function.

       Args:
       ----
           param: Description of parameter.

       Returns
       -------
           Description of return value.

       """
       return 42
   ```

3. **Import Order**: Imports are automatically sorted by pre-commit hooks
   - Standard library imports
   - Third-party imports
   - Local application imports

### Configuration Files

When adding new configuration options:
- Place YAML configs in the `config/` directory
- Document all configuration options
- Provide sensible defaults

## Testing

### Manual Testing

Before submitting changes, test your code:

1. Build the Docker image:
   ```bash
   icar_sim build
   ```

2. Run a test simulation:
   ```bash
   icar_sim run --count 5 -o outputs --config sample_config
   ```

3. Test in headless mode:
   ```bash
   icar_sim run --count 5 -o outputs --headless
   ```

### Validation

Ensure all checks pass:
```bash
# Run pre-commit checks
pre-commit run --all-files
```

## Submitting Changes

### Pull Request Process

1. Update your branch with the latest upstream changes:
   ```bash
   git fetch upstream
   git rebase upstream/main
   ```

2. Ensure all pre-commit checks pass:
   ```bash
   pre-commit run --all-files
   ```

3. Push your changes to your fork:
   ```bash
   git push origin feature/your-feature-name
   ```

4. Create a Pull Request on GitHub with:
   - Clear title describing the change
   - Detailed description of what changed and why
   - References to related issues
   - Screenshots/examples if applicable

### Pull Request Checklist

- [ ] Code follows the project's style guidelines
- [ ] All pre-commit checks pass
- [ ] Type hints are added to all functions
- [ ] Docstrings are added to all public APIs
- [ ] Manual testing completed successfully
- [ ] Commit messages are clear and descriptive
- [ ] Documentation updated (if needed)

## Project Structure

```
icar_2025_tutorial/
├── assets/              # USD assets (environments, robots, props)
├── config/              # YAML configuration files
├── docker/              # Docker configuration
├── icar_sim_sdg/        # Main Python package
│   ├── randomizers/     # Scene randomization modules
│   ├── writers/         # Data output writers
│   └── entrypoint.py    # Simulation entry point
├── icar_sim             # Main CLI script
└── setup.bash           # Environment setup script
```

### Adding New Randomizers

When adding a new randomizer:

1. Create a new file in `icar_sim_sdg/randomizers/`
2. Follow the pattern in `base_randomizer.py`
3. Add proper type hints and docstrings
4. Register with the randomizer system
5. Update configuration files as needed

### Adding New Writers

When adding a new writer:

1. Create a new file in `icar_sim_sdg/writers/`
2. Inherit from `BaseWriter` or Isaac Sim writer classes
3. Implement required methods with proper signatures
4. Add configuration support if needed

## Questions?

If you have questions or need help:
- Open an issue on GitHub
- Check existing issues and pull requests
- Review the README.md for usage instructions

## License

By contributing to this project, you agree that your contributions will be licensed under the same license as the project.

Thank you for contributing! 🚀
