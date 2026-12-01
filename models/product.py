class Product:
    """товар із каталогу"""

    def __init__(
        self,
        product_id: int,
        name: str,
        price: float,
        category: str,
    ) -> None:
        self.product_id = product_id
        self.name = name
        self.price = price
        self.category = category

    def __repr__(self) -> str:
        return (
            f"Product(product_id={self.product_id!r}, "
            f"name={self.name!r}, "
            f"price={self.price!r}, "
            f"category={self.category!r})"
        )