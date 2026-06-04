# Examples

These examples are intentionally small and deterministic.

## Event Overlay

```bash
python scripts/run_event_overlay_pipeline.py --provider fixture --input examples/fixtures/event_overlay_sample.csv --run-id demo-event
```

Expected output files:

- `outputs/events/event_overlay_article_demo-event.csv`
- `outputs/events/event_overlay_daily_demo-event.csv`
- `outputs/reports/event_overlay_review_demo-event.md`
- `outputs/reports/phase5_event_overlay_dashboard_demo-event.html`

## Intraday Nowcast

```bash
python scripts/run_intraday_nowcast_pipeline.py --input-raw examples/fixtures/raw_intraday_sample.csv --run-id demo-nowcast
```

Expected output files:

- `outputs/processed/intraday_ticker_feature_1h_demo-nowcast.csv`
- `outputs/processed/intraday_nowcast_signal_1h_demo-nowcast.csv`
- `outputs/nowcast_vectors/current_intraday_nowcast_1h_demo-nowcast.csv`
- `outputs/reports/intraday_nowcast_dashboard_1h_demo-nowcast.html`

## Notes

The daily market-state pipeline can fetch live market data and is therefore not used as the default offline example.
