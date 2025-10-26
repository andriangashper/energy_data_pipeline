import time
from pathlib import Path

from .transformations import RollingAveragesTransformation
from .utils import connect_db, count_new_records, get_last_processed


def main(
    db_path: Path = Path("data/analytics.duckdb"),
    run_interval_seconds: int = 60,
) -> None:
    print("Running Energy Data Transformer")

    # configure transformations
    transformation = RollingAveragesTransformation(window_size=5)

    while True:
        con = connect_db(db_path)

        # create table if needed
        transformation.create_table(con)

        # get last processed timestamp
        last_processed = get_last_processed(con, transformation.output_table, transformation.timestamp_column)

        # run transformation
        transformation.transform(con, last_processed)

        # count new records
        count = count_new_records(
            con,
            transformation.output_table,
            last_processed,
            transformation.timestamp_column,
        )

        con.close()

        if count > 0:
            print(f"Transformed {count} records into {transformation.output_table}")
        else:
            print("No new data to transform")

        print(f"Sleeping {run_interval_seconds}s...")
        time.sleep(run_interval_seconds)


if __name__ == "__main__":
    main()

    # NOTE: current implementation will have first 5 rows of the table wrong since there is no historical data.
