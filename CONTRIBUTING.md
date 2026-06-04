# Contributing

Thanks for considering a contribution.

This project is early-stage research infrastructure. The best contributions are small, reproducible, and test-backed.

## Good First Contributions

- Add or improve deterministic fixtures.
- Add historical validation cases with a clear citation trail.
- Improve schema documentation.
- Add tests for edge cases.
- Refactor pipeline code without changing output contracts.
- Add provider adapters that can be disabled in CI.

## Development Setup

```bash
python -m venv .venv
.venv\Scripts\activate
python -m pip install -e ".[dev]"
python -m pytest -q
```

## Pull Request Expectations

- Keep generated outputs small or omit them.
- Do not commit API keys, credentials, local absolute paths, or private data.
- Add or update tests for behavior changes.
- Keep network-dependent workflows optional.
- Mention whether a change affects output schemas.
- Update README or examples when user-facing commands change.

## Data and Methodology Contributions

For new scenario definitions, signals, event taxonomies, or validation cases, include:

- rationale,
- expected directionality,
- confidence/coverage limitations,
- sample input rows,
- expected output rows,
- and at least one test or validation fixture.

## Research-Only Boundary

Avoid language that implies investment advice or trade recommendations. This project should describe market-state diagnostics, not prescribe investment action.
