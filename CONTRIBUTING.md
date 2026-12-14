# Contributing

Thanks for helping improve AOS.

## Development

- Python 3.11+
- Install: `python -m pip install -e ".[dev]"`
- Tests: `pytest`
- Lint: `ruff check .`

## Expectations

- Keep the core provider-neutral and dependency-light.
- Add tests for behavior and permission boundaries.
- Document new integrations and their trust assumptions.
- Do not commit secrets, user data, generated databases, or vendored dependencies.
- Avoid claiming a capability is production-ready without integration tests and security review.

For substantial changes, open an issue first to agree on scope.
