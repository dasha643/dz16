import logging

from adapters.base import DataAdapter


logger = logging.getLogger(__name__)


class DataImporter:
    @staticmethod
    def import_data(adapter: DataAdapter, file_path: str) -> list:
        """імпортує дані через заданий адаптер"""

        logger.info("початок імпорту з файлу", file_path)
        products = adapter.read_data(file_path)
        logger.info("імпортовано продуктів", len(products))
        return products