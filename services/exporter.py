import csv
import json
import logging
import xml.etree.ElementTree as ET


logger = logging.getLogger(__name__)


class DataExporter:
    def export_to_csv(self, products, file_path):
        try:
            with open(
                file_path, mode="w", newline="", encoding="utf-8"
            ) as file:
                writer = csv.writer(file)
                writer.writerow(
                    ["product_id", "name", "price", "category"]
                )
                for prod in products:
                    writer.writerow(
                        [
                            prod.product_id,
                            prod.name,
                            prod.price,
                            prod.category,
                        ]
                    )
            logger.info("дані експортовано в CSV", file_path)
        except Exception as exc:
            logger.error("помилка експорту CSV", exc)

    def export_to_json(self, products, file_path):
        try:
            data = [
                {
                    "product_id": prod.product_id,
                    "name": prod.name,
                    "price": prod.price,
                    "category": prod.category,
                }
                for prod in products
            ]
            with open(file_path, mode="w", encoding="utf-8") as file:
                json.dump(data, file, indent=4, ensure_ascii=False)
            logger.info("дані експортовано в JSON", file_path)
        except Exception as exc:
            logger.error("помилка експорту JSON", exc)

    def export_to_xml(self, products, file_path):
        try:
            root = ET.Element("products")
            for prod in products:
                prod_elem = ET.SubElement(root, "product")
                ET.SubElement(
                    prod_elem, "product_id"
                ).text = str(prod.product_id)
                ET.SubElement(prod_elem, "name").text = prod.name
                ET.SubElement(
                    prod_elem, "price"
                ).text = str(prod.price)
                ET.SubElement(prod_elem, "category").text = prod.category

            tree = ET.ElementTree(root)
            ET.indent(tree, space="    ")
            tree.write(
                file_path, encoding="utf-8", xml_declaration=True
            )
            logger.info("дані експортовано в XML", file_path)
        except Exception as exc:
            logger.error("помилка експорту XML", exc)