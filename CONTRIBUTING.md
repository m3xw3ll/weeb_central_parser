# Contributing to CBZ Combiner

Thank you for your interest in contributing to CBZ Combiner! This document provides guidelines for contributing to the project.

## How to Contribute

### Reporting Bugs

If you find a bug, please open an issue on GitHub with:
- A clear description of the problem
- Steps to reproduce the issue
- Expected vs actual behavior
- Your Python version and operating system
- Example files or grouping configurations (if applicable)

### Suggesting Features

Feature suggestions are welcome! Please open an issue describing:
- The feature you'd like to see
- Why it would be useful
- How you envision it working

### Pull Requests

1. Fork the repository
2. Create a new branch (`git checkout -b feature/your-feature-name`)
3. Make your changes
4. Test your changes thoroughly
5. Commit your changes (`git commit -m 'Add some feature'`)
6. Push to the branch (`git push origin feature/your-feature-name`)
7. Open a Pull Request

### Code Style

- Follow PEP 8 guidelines for Python code
- Use type hints where appropriate
- Add docstrings to functions and classes
- Keep functions focused and single-purpose
- Write clear, descriptive variable names

### Testing

Before submitting a PR, please test your changes:
- Test with different chapter naming patterns
- Test with various grouping file configurations
- Test error handling (missing files, invalid ranges, etc.)
- Verify that existing functionality still works

### Documentation

If you add new features:
- Update the README.md with usage examples
- Add docstrings to new functions
- Update the help text in the argument parser if needed

## Development Setup

1. Clone the repository:
```bash
git clone https://github.com/yourusername/cbz-combiner.git
cd cbz-combiner
```

2. Create a virtual environment (optional but recommended):
```bash
python3 -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
```

3. No dependencies to install - the project uses only Python standard library!

## Questions?

Feel free to open an issue if you have any questions about contributing!
