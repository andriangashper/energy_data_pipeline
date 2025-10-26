from pydantic_settings import BaseSettings


class EnergyDataAPISettings(BaseSettings):
    # api configuration
    base_url: str = "https://api.energidataservice.dk/dataset"
    dataset_name: str = "PowerSystemRightNow"
    limit: int = 10
