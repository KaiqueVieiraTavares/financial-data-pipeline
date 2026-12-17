import json
from datetime import datetime
from pathlib import Path
from src.logger import logger
from src.config import RAW_DATA_DIR, PROCESSED_DATA_DIR


def save_raw_data(data: list[dict], pair: str) -> Path:
    return _save_data(data, pair, RAW_DATA_DIR)


def save_processed_data(data: list[dict], pair: str) -> Path:
    return _save_data(data, pair, PROCESSED_DATA_DIR)


def _save_data(data: list[dict], pair: str, directory: Path) -> Path:
    pair_dir = directory / pair
    pair_dir.mkdir(parents=True, exist_ok=True)
    timestamp = datetime.now().strftime("%y%m%d-%H%M%S")
    file_name = pair_dir / f"{pair}-{timestamp}.json"
    try:
        with open(file_name, "w", encoding="utf-8") as f:
            json.dump(data, f, ensure_ascii=False, indent=4)
        logger.info(f"Arquivo salvo com sucesso em {file_name}!")
        return file_name
    except OSError as e:
        logger.error(
            f"Ocorreu um erro inesperado ao salvar o arquivo: {file_name}: {e}"
        )
        raise


def get_latest_raw_data_by_pair(pair: str) -> list[dict]:
    return _get_latest_data_by_pair(RAW_DATA_DIR, pair)


def get_latest_processed_data_by_pair(pair: str) -> list[dict]:
    return _get_latest_data_by_pair(PROCESSED_DATA_DIR, pair)


def _get_latest_data_by_pair(directory: Path, pair: str) -> list[dict]:
    pair_dir = directory / pair
    files = sorted(pair_dir.glob(f"{pair}*.json"), reverse=True)
    if not files:
        raise FileNotFoundError(f"Nenhum arquivo json encontrado em {pair_dir}")
    latest_file = files[0]
    try:
        with open(latest_file, encoding="utf-8") as f:
            data = json.load(f)
    except (OSError, json.JSONDecodeError) as e:
        logger.error(f"Erro ao ler arquivo {latest_file}: {e}")
        raise
    logger.info(f"Arquivo {latest_file} lido com sucesso!")
    return data
