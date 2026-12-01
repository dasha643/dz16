import logging

import yaml

from adapters.base import DataAdapter
from models.product import Product


logger = logging.getLogger(__name__)


class YAMLAdapter(DataAdapter):
    def read_data(self, file_path: str) -> list:
        products = []
        try:
            with open(file_path, mode="r", encoding="utf-8") as file:
                data = yaml.safe_load(file) or []
                for item in data:
                    try:
                        product = Product(
                            product_id=int(item["product_id"]),
                            name=item["name"],
                            price=float(item["price"]),
                            category=item["category"],
                        )
                        products.append(product)
                    except (ValueError, KeyError) as exp:
                        logger.error(
                            "помилка в даних YAML. деталі",
                            item,
                            exp,
                        )
        except FileNotFoundError:
            logger.error("файл не знайдено", file_path)
        except yaml.YAMLError as exp:
            logger.error("помилка парсингу YAML", exp)
        return products