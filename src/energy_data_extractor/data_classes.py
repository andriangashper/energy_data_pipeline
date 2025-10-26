from datetime import datetime

from pydantic import BaseModel, Field


class PowerSystemRecord(BaseModel):
    """single record from PowerSystemRightNow dataset"""

    # timestamps
    minutes1_utc: datetime = Field(alias="Minutes1UTC")
    minutes1_dk: datetime = Field(alias="Minutes1DK")

    # production
    co2_emission: float = Field(alias="CO2Emission")
    production_ge_100mw: float | None = Field(None, alias="ProductionGe100MW")
    production_lt_100mw: float | None = Field(None, alias="ProductionLt100MW")
    solar_power: float | None = Field(None, alias="SolarPower")
    offshore_wind_power: float | None = Field(None, alias="OffshoreWindPower")
    onshore_wind_power: float | None = Field(None, alias="OnshoreWindPower")

    # exchange
    exchange_sum: float | None = Field(None, alias="Exchange_Sum")
    exchange_dk1_de: float | None = Field(None, alias="Exchange_DK1_DE")
    exchange_dk1_nl: float | None = Field(None, alias="Exchange_DK1_NL")
    exchange_dk1_gb: float | None = Field(None, alias="Exchange_DK1_GB")
    exchange_dk1_no: float | None = Field(None, alias="Exchange_DK1_NO")
    exchange_dk1_se: float | None = Field(None, alias="Exchange_DK1_SE")
    exchange_dk1_dk2: float | None = Field(None, alias="Exchange_DK1_DK2")
    exchange_dk2_de: float | None = Field(None, alias="Exchange_DK2_DE")
    exchange_dk2_se: float | None = Field(None, alias="Exchange_DK2_SE")
    exchange_bornholm_se: float | None = Field(None, alias="Exchange_Bornholm_SE")

    # balancing
    afrr_activated_dk1: float | None = Field(None, alias="aFRR_ActivatedDK1")
    afrr_activated_dk2: float | None = Field(None, alias="aFRR_ActivatedDK2")
    mfrr_activated_dk1: float | None = Field(None, alias="mFRR_ActivatedDK1")
    mfrr_activated_dk2: float | None = Field(None, alias="mFRR_ActivatedDK2")
    imbalance_dk1: float | None = Field(None, alias="ImbalanceDK1")
    imbalance_dk2: float | None = Field(None, alias="ImbalanceDK2")

    # metadata (added by extractor)
    extracted_at: datetime | None = None


class APIResponse(BaseModel):
    """response from the API"""

    total: int
    limit: int
    dataset: str
    records: list[PowerSystemRecord]
