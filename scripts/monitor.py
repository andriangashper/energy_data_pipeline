import time
from pathlib import Path

import duckdb


def monitor(db_path: Path = Path("data/analytics.duckdb"), monitor_interval_seconds: int = 60) -> None:
    """show last 10 records from each table"""

    if not db_path.exists():
        print(f"database not found: {db_path}")
        return

    while True:
        con = duckdb.connect(str(db_path), read_only=True)

        print("\nRAW DATA (last 10):")
        print(
            con.execute(
                """
            SELECT * FROM energy_raw_data
            ORDER BY minutes1_utc DESC
            LIMIT 10
        """
            ).fetchdf()
        )

        print("\nCLEAN DATA (last 10):")
        print(
            con.execute(
                """
            SELECT * FROM energy_clean_data
            ORDER BY minutes1_utc DESC
            LIMIT 10
        """
            ).fetchdf()
        )

        con.close()

        print(f"Sleeping {monitor_interval_seconds}s...")
        time.sleep(monitor_interval_seconds)


if __name__ == "__main__":
    monitor()
