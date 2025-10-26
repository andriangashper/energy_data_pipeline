import requests

from src.energy_data_extractor.config import EnergyDataAPISettings
from src.energy_data_extractor.data_classes import APIResponse, PowerSystemRecord


class EnergyDataAPIClient:
    """client for fetching data from energidataservice.dk"""

    def __init__(self, settings: EnergyDataAPISettings):
        self.settings = settings
        self.session = requests.Session()

    def fetch_latest(
        self,
    ) -> list[PowerSystemRecord]:
        url = f"{self.settings.base_url}/{self.settings.dataset_name}"
        params = {
            "limit": self.settings.limit,
        }

        response = self.session.get(url, params=params)
        response.raise_for_status()

        # parse and validate with Pydantic
        result = APIResponse(**response.json())

        return result.records
