import openpyxl
import logging
from adapters.base import DataAdapter
from models.product import Product

logger = logging.getLogger(__name__)


class ExcelAdapter(DataAdapter):
    def read_data(self, file_path: str) -> list:
        products = []
        try:
            workbook = openpyxl.load_workbook(file_path, data_only=True)
            sheet = workbook.active

            headers = [cell.value for cell in sheet[1]]

            required_headers = ['product_id', 'name', 'price', 'category']
            if not all(header in headers for header in required_headers):
                logger.error(f"помилка структури Excel. нема обов'язкових колонок. знайдено {headers}")
                return []

            col_idx = {header: headers.index(header) for header in required_headers}

            for row in sheet.iter_rows(min_row=2, values_only=True):
                if row is None or all(value is None for value in row):
                    continue
                try:
                    product = Product(
                        product_id=int(row[col_idx['product_id']]),
                        name=str(row[col_idx['name']]),
                        price=float(row[col_idx['price']]),
                        category=str(row[col_idx['category']])
                    )
                    products.append(product)
                except (ValueError, TypeError) as exp:
                    logger.error(f"помилка в рядку Excel {row}. деталі {exp}")
        except FileNotFoundError:
            logger.error(f"файл не знайдено {file_path}")
        except Exception as exp:
            logger.error(f"помилка читання Excel {exp}")
        return products