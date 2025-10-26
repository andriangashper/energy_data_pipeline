from abc import ABC, abstractmethod
from datetime import datetime

import duckdb


class Transformation(ABC):
    """base class for all transformations"""

    @property
    @abstractmethod
    def output_table(self) -> str:
        pass

    @property
    @abstractmethod
    def raw_table(self) -> str:
        pass

    @property
    def timestamp_column(self) -> str:
        return "minutes1_utc"

    @abstractmethod
    def create_table(self, con: duckdb.DuckDBPyConnection) -> None:
        pass

    @abstractmethod
    def transform(self, con: duckdb.DuckDBPyConnection, last_processed: datetime) -> None:
        pass


class RollingAveragesTransformation(Transformation):
    """5-minute rolling averages for some energy data columns"""

    def __init__(self, window_size: int = 5):
        self.window_size = window_size

    @property
    def output_table(self) -> str:
        return "energy_clean_data"

    @property
    def raw_table(self) -> str:
        return "energy_raw_data"

    def create_table(self, con: duckdb.DuckDBPyConnection) -> None:
        con.execute(
            f"""
            CREATE TABLE IF NOT EXISTS {self.output_table} (
                minutes1_utc TIMESTAMP PRIMARY KEY,
                co2_emission_avg DOUBLE,
                production_ge_100mw_avg DOUBLE,
                production_lt_100mw_avg DOUBLE,
                solar_power_avg DOUBLE,
                offshore_wind_power_avg DOUBLE,
                onshore_wind_power_avg DOUBLE,
                hour INTEGER,
                transformed_at TIMESTAMP
            )
        """
        )

    def transform(self, con: duckdb.DuckDBPyConnection, last_processed: datetime) -> None:
        window = f"ORDER BY minutes1_utc ROWS BETWEEN {self.window_size - 1} PRECEDING AND CURRENT ROW"
        now = datetime.now()

        con.execute(
            f"""
            INSERT INTO {self.output_table}
            SELECT * FROM (
                SELECT
                    minutes1_utc,
                    AVG(co2_emission) OVER ({window}) AS co2_emission_avg,
                    AVG(production_ge_100mw) OVER ({window}) AS production_ge_100mw_avg,
                    AVG(production_lt_100mw) OVER ({window}) AS production_lt_100mw_avg,
                    AVG(solar_power) OVER ({window}) AS solar_power_avg,
                    AVG(offshore_wind_power) OVER ({window}) AS offshore_wind_power_avg,
                    AVG(onshore_wind_power) OVER ({window}) AS onshore_wind_power_avg,
                    EXTRACT(HOUR FROM minutes1_utc) AS hour,
                    '{now}' AS transformed_at
                FROM {self.raw_table}
                WHERE minutes1_utc > '{last_processed}'::TIMESTAMP - INTERVAL '{self.window_size} minutes'
                ORDER BY minutes1_utc
            )
            WHERE minutes1_utc > '{last_processed}'::TIMESTAMP
            ON CONFLICT (minutes1_utc) DO NOTHING
        """
        )
