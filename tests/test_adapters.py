import pytest
import os
import tempfile
from adapters.csv_adapter import CSVAdapter
from adapters.json_adapter import JSONAdapter
from adapters.xml_adapter import XMLAdapter
from adapters.yaml_adapter import YAMLAdapter


@pytest.fixture
def temp_file():
    fd, path = tempfile.mkstemp()
    os.close(fd)
    yield path
    if os.path.exists(path):
        os.remove(path)


def test_csv_adapter_valid_data(temp_file):
    with open(temp_file, 'w', encoding='utf-8') as file:
        file.write("product_id,name,price,category\n1,тест,100.5,категорія")

    adapter = CSVAdapter()
    products = adapter.read_data(temp_file)

    assert len(products) == 1
    assert products[0].product_id == 1
    assert products[0].name == "тест"
    assert products[0].price == 100.5


def test_csv_adapter_invalid_price(temp_file):
    with open(temp_file, 'w', encoding='utf-8') as file:
        file.write("product_id,name,price,category\n1,тест,ABC,категорія")

    adapter = CSVAdapter()
    products = adapter.read_data(temp_file)

    assert len(products) == 0


def test_json_adapter_valid_data(temp_file):
    with open(temp_file, 'w', encoding='utf-8') as file:
        file.write('[{"product_id": 2, "name": "тест JSON", "price": 200, "category": "кат"}]')

    adapter = JSONAdapter()
    products = adapter.read_data(temp_file)

    assert len(products) == 1
    assert products[0].product_id == 2
    assert products[0].name == "тест JSON"


def test_json_adapter_missing_field(temp_file):
    with open(temp_file, 'w', encoding='utf-8') as file:
        file.write('[{"product_id": 2, "name": "тест", "category": "кат"}]')

    adapter = JSONAdapter()
    products = adapter.read_data(temp_file)

    assert len(products) == 0


def test_xml_adapter_valid_data(temp_file):
    xml_content = """<?xml version="1.0" encoding="UTF-8"?>
    <products>
        <product>
            <product_id>3</product_id>
            <name>тест XML</name>
            <price>300.0</price>
            <category>кат</category>
        </product>
    </products>"""
    with open(temp_file, 'w', encoding='utf-8') as file:
        file.write(xml_content)

    adapter = XMLAdapter()
    products = adapter.read_data(temp_file)

    assert len(products) == 1
    assert products[0].product_id == 3


def test_yaml_adapter_valid_data(temp_file):
    yaml_content = """
- product_id: 4
  name: "тест YAML"
  price: 400.0
  category: "кат"
"""
    with open(temp_file, 'w', encoding='utf-8') as file:
        file.write(yaml_content)

    adapter = YAMLAdapter()
    products = adapter.read_data(temp_file)

    assert len(products) == 1
    assert products[0].product_id == 4