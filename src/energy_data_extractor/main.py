import time
from datetime import datetime
from pathlib import Path

from .client import EnergyDataAPIClient
from .config import EnergyDataAPISettings
from .exporter import write_to_duckdb


def main(
    output_db_path: Path = Path("data/analytics.duckdb"),
    output_table_name: str = "energy_raw_data",
    extract_interval_seconds: int = 60,
) -> None:
    print("Running Energy Data Extractor")

    energy_data_settings = EnergyDataAPISettings()
    energy_data_client = EnergyDataAPIClient(energy_data_settings)

    while True:
        records = energy_data_client.fetch_latest()
        print(f"Fetched {len(records)} records")

        # convert to dicts with metadata
        now = datetime.now()
        data = [{**record.model_dump(), "extracted_at": now} for record in records]

        write_to_duckdb(
            data=data,
            table_name=output_table_name,
            db_path=output_db_path,
            primary_key="minutes1_utc",
        )

        print(f"Sleeping {extract_interval_seconds}s...")
        time.sleep(extract_interval_seconds)


if __name__ == "__main__":
    main()

    # NOTE: current implementation does backfill data more than the fetching limit
