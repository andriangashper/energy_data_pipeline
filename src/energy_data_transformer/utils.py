from datetime import datetime
from pathlib import Path

import duckdb


def get_last_processed(
    con: duckdb.DuckDBPyConnection,
    table_name: str,
    timestamp_column: str,
) -> datetime:
    """get most recent timestamp from output table"""
    try:
        result = con.execute(f"""
            SELECT COALESCE(MAX({timestamp_column}), '1970-01-01'::TIMESTAMP)
            FROM {table_name}
        """).fetchone()[0]  # type: ignore
        return result
    except Exception:
        return datetime(1970, 1, 1)


def count_new_records(
    con: duckdb.DuckDBPyConnection,
    table_name: str,
    last_processed: datetime,
    timestamp_column: str,
) -> int:
    """count records added since last_processed timestamp"""
    return con.execute(
        f"""
        SELECT COUNT(*) FROM {table_name}
        WHERE {timestamp_column} > '{last_processed}'::TIMESTAMP
    """
    ).fetchone()[0]  # type: ignore


def connect_db(db_path: Path) -> duckdb.DuckDBPyConnection:
    """create database connection"""
    db_path.parent.mkdir(parents=True, exist_ok=True)
    return duckdb.connect(str(db_path))
