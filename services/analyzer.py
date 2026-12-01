from collections import defaultdict


class DataAnalyzer:
    """аналітика над списком товарів"""

    @staticmethod
    def calculate_total_value(products: list) -> float:
        """сумарна вартість товарів"""

        return sum(product.price for product in products)

    @staticmethod
    def calculate_average_price(products: list) -> float:
        """середня ціна товарів"""

        if not products:
            return 0.0
        return DataAnalyzer.calculate_total_value(products) / len(products)

    @staticmethod
    def get_most_expensive(products: list):
        """найдорожчий товар або None, якщо список пустий"""

        if not products:
            return None
        return max(products, key=lambda product: product.price)

    @staticmethod
    def group_by_category(products: list) -> dict:
        """групує товари за категорією"""

        grouped = defaultdict(list)
        for product in products:
            grouped[product.category].append(product)
        return dict(grouped)