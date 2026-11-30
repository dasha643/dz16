class DataAnalyzer:
    def calculate_total_value(self, products):
        return sum(prod.price for prod in products)

    def calculate_average_price(self, products):
        if not products:
            return 0.0
        return self.calculate_total_value(products) / len(products)

    def get_most_expensive(self, products):
        if not products:
            return None
        return max(products, key=lambda prod: prod.price)

    def group_by_category(self, products):
        grouped = {}
        for prod in products:
            if prod.category not in grouped:
                grouped[prod.category] = []
            grouped[prod.category].append(prod)
        return grouped