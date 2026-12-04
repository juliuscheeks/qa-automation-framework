
# QA Automation Framework

## Project Overview

An evolving software test automation framework
demonstrating professional quality engineering,
risk-based testing, and automated verification.

## Objectives

- Establish a scalable automated testing framework.
- Demonstrate requirements-based software testing.
- Implement positive and negative testing.
- Apply boundary value analysis.
- Integrate automated quality gates into CI/CD.

## Technologies

- Python
- Pytest
- Git
- GitHub
- Visual Studio Code

## Initial Test Coverage

Requirement ID: SEC-001

The application shall reject passwords containing
fewer than 12 characters.

### Test Design

- Empty input
- Invalid input length
- Lower boundary
- Exact boundary
- Upper boundary
- Valid input

## Installation

Create a Python virtual environment and install
the required dependencies.

    python -m pip install -r requirements.txt

## Execute Tests

    python -m pytest -v

## Project Roadmap

- [x] Initialize repository
- [x] Create initial parameterized tests
- [ ] Implement reusable test utilities
- [ ] Add API testing
- [ ] Add UI testing
- [ ] Generate automated reports
- [ ] Implement GitHub Actions
- [ ] Integrate security testing
- [ ] Establish automated quality gates

## Author

Julius Cheeks

Software Quality Engineering | QA | Cybersecurity