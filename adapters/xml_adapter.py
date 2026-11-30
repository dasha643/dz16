import xml.etree.ElementTree as ET
import logging
from adapters.base import DataAdapter
from models.product import Product

logger = logging.getLogger(__name__)

class XMLAdapter(DataAdapter):
    def read_data(self, file_path: str) -> list:
        products = []
        try:
            tree = ET.parse(file_path)
            root = tree.getroot()
            for item in root.findall('product'):
                try:
                    product = Product(
                        product_id=int(item.find('product_id').text),
                        name=item.find('name').text,
                        price=float(item.find('price').text),
                        category=item.find('category').text
                    )
                    products.append(product)
                except (ValueError, AttributeError) as exp:
                    logger.error(f"помилка в елементі XML {ET.tostring(item)}. деталі {exp}")
        except FileNotFoundError:
            logger.error(f"файл не знайдено {file_path}")
        except ET.ParseError as exp:
            logger.error(f"помилка парсингу XML {exp}")
        return products