# Market Scenario Lab

Transparent market-regime and scenario-vector research tooling for Korea/US cross-asset diagnostics.

Market Scenario Lab turns observable market features, reviewed event overlays, and intraday signals into reproducible scenario vectors. It is designed for researchers and maintainers who want market-state diagnostics that are inspectable, testable, and versionable instead of hidden in notebooks.

> Research-only notice: this project is not investment advice, trading advice, or a portfolio recommendation system. Outputs are diagnostic signals for research and validation.

## What It Does

- Builds a structured daily market-state scenario vector from cross-asset features.
- Aggregates reviewed macro/news/event overlays into scenario-level scores.
- Merges structured scores and event overlays into final scenario confidence.
- Produces 1-hour intraday nowcast vectors for provisional Korea-market risk signals.
- Runs historical validation summaries against labeled market cases.
- Ships with pytest coverage for the core transformation and validation logic.

## Why It Exists

Market-regime research often lives in spreadsheets, notebooks, or opaque dashboards. This repository aims to make the pipeline explicit:

```text
market features -> structured scenario state -> event overlay -> final scenario vector
                                      |
                         validation and review artifacts
```

The current scenario lens focuses on Korea/US cross-asset conditions: rates, USD/KRW, global risk appetite, Korea equity breadth, semiconductors, commodities, and defensive rotation.

## Repository Layout

```text
.
|-- scripts/
|   |-- market_state_engine.py
|   |-- run_market_state_pipeline.py
|   |-- event_overlay_engine.py
|   |-- run_event_overlay_pipeline.py
|   |-- final_market_state_engine.py
|   |-- run_final_market_state_pipeline.py
|   |-- intraday_nowcast_engine.py
|   |-- run_intraday_nowcast_pipeline.py
|   |-- run_historical_validation.py
|   `-- validate_phase4_outputs.py
|-- inputs/
|   `-- reviewed fixture inputs
|-- validation/
|   `-- historical validation case registry
|-- examples/
|   |-- fixtures/
|   `-- outputs/
`-- tests/
```

## Quickstart

Requirements:

- Python 3.11+
- Runtime examples use the Python standard library; the `dev` extra installs pytest for tests.

Create a virtual environment if desired:

```bash
python -m venv .venv
.venv\Scripts\activate
python -m pip install -e ".[dev]"
```

Run tests:

```bash
python -m pytest -q
```

Run a fixture-based event overlay example:

```bash
python scripts/run_event_overlay_pipeline.py --provider fixture --input examples/fixtures/event_overlay_sample.csv --run-id demo-event
```

Run an intraday nowcast from a prepared raw CSV:

```bash
python scripts/run_intraday_nowcast_pipeline.py --input-raw examples/fixtures/raw_intraday_sample.csv --run-id demo-nowcast
```

The daily market-state pipeline can fetch market data from Yahoo endpoints:

```bash
python scripts/run_market_state_pipeline.py --run-id demo-daily --lookback-years 2
```

Network-dependent commands are intentionally separate from the offline tests.

## Core Pipelines

### Phase 4: Structured Scenario Vector

`scripts/run_market_state_pipeline.py` builds daily scenario features, market factor rows, driver tables, and machine-readable scenario vectors.

Primary outputs:

- `outputs/processed/scenario_registry_<run_id>.csv`
- `outputs/processed/scenario_feature_daily_<run_id>.csv`
- `outputs/processed/scenario_state_daily_<run_id>.csv`
- `outputs/processed/market_factor_daily_<run_id>.csv`
- `outputs/reports/scenario_driver_table_<run_id>.csv`
- `outputs/scenario_vectors/current_scenario_vector_<run_id>.csv`

### Phase 5: Event Overlay

`scripts/run_event_overlay_pipeline.py` normalizes reviewed macro/news/event records into scenario-level overlay scores.

Primary outputs:

- `outputs/events/event_overlay_article_<run_id>.csv`
- `outputs/events/event_overlay_daily_<run_id>.csv`
- `outputs/reports/event_overlay_review_<run_id>.md`
- `outputs/reports/phase5_event_overlay_dashboard_<run_id>.html`

### Phase 6: Final Merge

`scripts/run_final_market_state_pipeline.py` combines structured scenario state with event overlays.

Primary outputs:

- `outputs/final/final_market_state_daily_<run_id>.csv`
- `outputs/final/scenario_confidence_<run_id>.csv`
- `outputs/final/top_active_scenarios_<run_id>.json`

### Intraday Nowcast

`scripts/run_intraday_nowcast_pipeline.py` creates provisional 1-hour nowcast signals for same-day Korea-market risk context.

Primary outputs:

- `outputs/processed/intraday_ticker_feature_1h_<run_id>.csv`
- `outputs/processed/intraday_nowcast_signal_1h_<run_id>.csv`
- `outputs/nowcast_vectors/current_intraday_nowcast_1h_<run_id>.csv`

## Validation

The test suite covers:

- event schema validation, deduplication, review gating, and aggregation
- final score/confidence merge logic
- historical validation summaries
- intraday nowcast vector construction
- manifest sync behavior for optional downstream product integrations
- market-state pipeline invariants

Run:

```bash
python -m pytest -q
```

Validate generated Phase 4 outputs:

```bash
python scripts/validate_phase4_outputs.py --run-id <run_id>
```

## Data and Provider Notes

- Fixture workflows are designed to be reproducible without API keys.
- Live provider integrations are optional and should not be required by CI.
- Event rows are intentionally schema-checked before aggregation.
- Missing evidence or low-confidence extraction should be routed to review rather than blindly promoted into final scenario scores.

## Project Status

This is an early-stage open research engine extracted from a larger market-risk research project. The standalone repository focuses on reproducibility, schema clarity, and maintainability before expanding provider integrations.

## License

Apache-2.0. See `LICENSE`.

## Disclaimer

See `DISCLAIMER.md`. This project provides diagnostic research outputs only and must not be used as a sole basis for investment or risk decisions.
