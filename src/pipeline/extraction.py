import requests
from src.logger import logger
from src.config import settings
PARES = ["USD-BRL", "EUR-BRL", "BTC-BRL"]

def fetch_historic_data(par: str, dias: int) -> list[dict]:
    try:
        url = f"{settings.API_BASE_URL}/json/daily/{par}/{dias}"
        response = requests.get(url, timeout=10)
        response.raise_for_status()
        data = response.json()
        logger.info(f"Requisição em {url} feita com sucesso!")
        return data
    except requests.exceptions.RequestException as e:
        logger.error(f"Ocorreu um erro: {e}")
        raise



