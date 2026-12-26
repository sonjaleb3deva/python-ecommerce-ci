PROMO_CODES = {
    "WELCOME10": 10,
    "SALE25": 25,
    "HALF50": 50,
}


class Product:
    def __init__(self, product_id: str, name: str, price: float, stock: int):
        if price < 0 or stock < 0:
            raise ValueError("Цена и количество на складе не могут быть отрицательными")
        self.id = product_id
        self.name = name
        self.price = price
        self.stock = stock


class ShoppingCart:
    def __init__(self, products: list[Product]):
        self.catalog = {item.id: item for item in products}
        self.items: dict[str, int] = {}

    def add_item(self, product_id: str, quantity: int):
        if quantity <= 0:
            raise ValueError("Количество должно быть больше нуля")
        if product_id not in self.catalog:
            raise ValueError("Товар не найден")

        new_quantity = self.items.get(product_id, 0) + quantity
        if new_quantity > self.catalog[product_id].stock:
            raise ValueError("Недостаточно товара на складе")

        self.items[product_id] = new_quantity

    def remove_item(self, product_id: str, quantity: int | None = None):
        if product_id not in self.items:
            raise ValueError("Товара нет в корзине")
        if quantity is not None and quantity <= 0:
            raise ValueError("Количество для удаления должно быть больше нуля")

        # кол-во не указано или >= текущего, убираем товар полностью
        if quantity is None or quantity >= self.items[product_id]:
            del self.items[product_id]
        else:
            self.items[product_id] -= quantity


    # скидки
    def get_total(self, promo_code: str | None = None) -> float:
        total = 0.0
        for product_id, quantity in self.items.items():
            total += self.catalog[product_id].price * quantity

        if promo_code is not None:
            if promo_code not in PROMO_CODES:
                raise ValueError("Недействительный промокод")
            discount = PROMO_CODES[promo_code]
            total = total * (100 - discount) / 100

        return round(total, 2)
