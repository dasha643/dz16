import logging
from pathlib import Path

from adapters.csv_adapter import CSVAdapter
from adapters.excel_adapter import ExcelAdapter
from adapters.json_adapter import JSONAdapter
from adapters.xml_adapter import XMLAdapter
from adapters.yaml_adapter import YAMLAdapter
from services.analyzer import DataAnalyzer
from services.exporter import DataExporter
from services.importer import DataImporter

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s - %(name)s - %(levelname)s - %(message)s",
)
logger = logging.getLogger(__name__)


def get_adapter(file_path: str):
    """визначення адаптера за розширенням файлу"""

    ext = Path(file_path).suffix.lower()
    adapters = {
        ".csv": CSVAdapter,
        ".json": JSONAdapter,
        ".xml": XMLAdapter,
        ".yaml": YAMLAdapter,
        ".yml": YAMLAdapter,
        ".xlsx": ExcelAdapter,
    }
    adapter_cls = adapters.get(ext)
    if adapter_cls is None:
        raise ValueError(f"непідтримуваний формат файлу {ext}")
    return adapter_cls()


def main():
    base_dir = Path(__file__).parent
    data_dir = base_dir / "data"
    output_dir = base_dir / "output"

    output_dir.mkdir(exist_ok=True)

    importer = DataImporter()
    analyzer = DataAnalyzer()
    exporter = DataExporter()

    files_to_test = [
        data_dir / "products.csv",
        data_dir / "products.json",
        data_dir / "products.xml",
        data_dir / "products.yaml",
        data_dir / "products.xlsx",
    ]

    for file_path in files_to_test:
        if not file_path.exists():
            logger.warning(
                "файл не знайдено, ідемо далі", file_path
            )
            continue

        logger.info("обробка файлу", file_path.name)

        try:
            adapter = get_adapter(str(file_path))
            products = importer.import_data(adapter, str(file_path))

            if not products:
                logger.warning(
                    "не вдалося імпортувати дані або файл пустий"
                )
                continue

            total = analyzer.calculate_total_value(products)
            avg = analyzer.calculate_average_price(products)
            expensive = analyzer.get_most_expensive(products)
            grouped = analyzer.group_by_category(products)

            print(f"загальна вартість {total:.2f}")
            print(f"середня ціна {avg:.2f}")
            if expensive:
                print(
                    f"найдорожчий товар {expensive.name} "
                    f"({expensive.price})"
                )
            print(f"категорії {list(grouped.keys())}")

            file_stem = file_path.stem
            exporter.export_to_csv(
                products, output_dir / f"{file_stem}_exported.csv"
            )
            exporter.export_to_json(
                products, output_dir / f"{file_stem}_exported.json"
            )
            exporter.export_to_xml(
                products, output_dir / f"{file_stem}_exported.xml"
            )

        except Exception as exc:
            logger.error(
                "помилка при обробці",
                file_path,
                exc,
                exc_info=True,
            )


if __name__ == "__main__":
    main()