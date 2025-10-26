from pathlib import Path
from typing import Any

import duckdb
import pyarrow as pa


def write_to_duckdb(
    data: list[dict[str, Any]],
    table_name: str,
    db_path: Path,
    primary_key: str,
) -> None:
    """
    write any list of dicts to duckdb - infers schema automatically
    """
    if not data:
        print("no data to write")
        return

    db_path.parent.mkdir(parents=True, exist_ok=True)
    con = duckdb.connect(str(db_path))

    arrow_table = pa.Table.from_pylist(data)
    con.register("temp_data", arrow_table)

    # create table from first row structure
    con.execute(f"""
        CREATE TABLE IF NOT EXISTS {table_name} AS
        SELECT * FROM temp_data
        WHERE 1=0
    """)

    # set primary key to prevent duplicates
    try:
        con.execute(f"ALTER TABLE {table_name} ADD PRIMARY KEY ({primary_key})")
    except Exception:
        pass  # already has primary key

    # count before insert
    count_before = con.execute(f"SELECT COUNT(*) FROM {table_name}").fetchone()[0]  # type: ignore

    # handle duplicates with ON CONFLICT
    con.execute(f"""
        INSERT INTO {table_name}
        SELECT * FROM temp_data
        ON CONFLICT ({primary_key}) DO NOTHING
    """)

    # calculate rows inserted
    count_after = con.execute(f"SELECT COUNT(*) FROM {table_name}").fetchone()[0]  # type: ignore
    rows_inserted = count_after - count_before

    con.unregister("temp_data")
    con.close()

    print(f"Wrote {rows_inserted} new records to {table_name}")
