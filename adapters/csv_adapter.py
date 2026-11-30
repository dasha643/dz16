import csv
import logging
from adapters.base import DataAdapter
from models.product import Product

logger = logging.getLogger(__name__)

class CSVAdapter(DataAdapter):
    def read_data(self, file_path: str) -> list:
        products = []
        try:
            with open(file_path, mode='r', encoding='utf-8') as file:
                reader = csv.DictReader(file)
                for row in reader:
                    try:
                        product = Product(
                            product_id=int(row['product_id']),
                            name=row['name'],
                            price=float(row['price']),
                            category=row['category']
                        )
                        products.append(product)
                    except (ValueError, KeyError) as exp:
                        logger.error(f"помилка в рядку CSV {row}. деталі {exp}")
        except FileNotFoundError:
            logger.error(f"файл не знайдено {file_path}")
        except Exception as exp:
            logger.error(f"помилка читання CSV {exp}")
        return products