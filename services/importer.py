import logging
from adapters.base import DataAdapter

logger = logging.getLogger(__name__)

class DataImporter:
    def import_data(self, adapter: DataAdapter, file_path: str) -> list:
        logger.info(f"початок імпорту з файлу {file_path}")
        products = adapter.read_data(file_path)
        logger.info(f"імпортовано {len(products)} продуктів")
        return products