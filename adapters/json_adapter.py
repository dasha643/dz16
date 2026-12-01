import json
import logging

from adapters.base import DataAdapter
from models.product import Product


logger = logging.getLogger(__name__)


class JSONAdapter(DataAdapter):
    def read_data(self, file_path: str) -> list:
        products = []
        try:
            with open(file_path, mode="r", encoding="utf-8") as file:
                data = json.load(file)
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
                            "помилка в даних JSON. деталі", item, exp
                        )
        except FileNotFoundError:
            logger.error("файл не знайдено", file_path)
        except json.JSONDecodeError as exp:
            logger.error("помилка парсингу JSON", exp)
        return products