# Contributing

Thank you for your interest in improving gridcalc!

## Development Setup

```bash
git clone https://github.com/izag8216/gridcalc.git
cd gridcalc
python -m venv .venv
source .venv/bin/activate
pip install -e ".[dev]"
```

## Running Tests

```bash
pytest
```

With coverage:

```bash
pytest --cov=gridcalc --cov-report=term-missing
```

## Linting

```bash
ruff check src tests
ruff format src tests
```

## Pull Request Process

1. Fork the repository
2. Create a feature branch: `git checkout -b feat/my-feature`
3. Commit with conventional messages: `feat:`, `fix:`, `docs:`, `refactor:`
4. Ensure tests pass and coverage stays above 80%
5. Open a PR with a clear description

## Coding Standards

- Python 3.10+ typing
- Google-style docstrings
- No external runtime dependencies (stdlib only)
- All public functions must have tests
