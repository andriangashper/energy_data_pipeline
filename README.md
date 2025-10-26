# Energy Data Pipeline

Real-time data pipeline that fetches energy data from Danish API, calculates 5-minute rolling averages, and stores in DuckDB for ML model input.

## Quick Start

Run these commands in separate terminals:
```bash
# terminal 1: extract data from API
python -m src.energy_data_extractor.main

# terminal 2: transform data (rolling averages)
python -m src.energy_data_transformer.main

# terminal 3: monitor pipeline
python scripts/monitor.py
```

## Requirements
```bash
uv sync
```

## Architecture Decisions

**ELT over ETL:** Raw data preserved which enables backfill. Re-transformation with new logic.

**DuckDB:** Embedded analytical database with native columnar storage, perfect for fast aggregations.
