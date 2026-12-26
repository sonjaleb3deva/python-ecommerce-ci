import pytest
from src.shop import Product, ShoppingCart


@pytest.fixture
def cart():
    return ShoppingCart([
        Product("prod_1", "Смартфон", 30000.0, 5),
        Product("prod_2", "Наушники", 2500.0, 10),
    ])


def test_product_creation():
    p = Product("prod_102", "Смартфон", 25000.0, 7)
    assert p.id == "prod_102"
    assert p.name == "Смартфон"
    assert p.price == 25000.0
    assert p.stock == 7


def test_product_invalid():
    with pytest.raises(ValueError):
        Product("prod_1", "Тест", -100, 5)
    with pytest.raises(ValueError):
        Product("prod_1", "Тест", 100, -5)


def test_add_item(cart):
    cart.add_item("prod_1", 2)
    cart.add_item("prod_1", 1)
    assert cart.items == {"prod_1": 3}


def test_add_item_errors(cart):
    with pytest.raises(ValueError):
        cart.add_item("prod_1", 0)
    with pytest.raises(ValueError):
        cart.add_item("prod_1", -2)
    with pytest.raises(ValueError):
        cart.add_item("unknown_id", 1)
    with pytest.raises(ValueError):
        cart.add_item("prod_1", 6)


def test_remove_item(cart):
    cart.add_item("prod_2", 5)
    cart.remove_item("prod_2", 2)
    assert cart.items == {"prod_2": 3}

    cart.remove_item("prod_2", 10)
    assert cart.items == {}

    cart.add_item("prod_1", 2)
    cart.remove_item("prod_1")
    assert cart.items == {}


def test_remove_item_errors(cart):
    with pytest.raises(ValueError):
        cart.remove_item("prod_1")
    cart.add_item("prod_1", 2)
    with pytest.raises(ValueError):
        cart.remove_item("prod_1", 0)


def test_get_total(cart):
    assert cart.get_total() == 0.0
    cart.add_item("prod_1", 1)
    cart.add_item("prod_2", 2)
    assert cart.get_total() == 35000.0

#скидки
def test_get_total_with_promo(cart):
    cart.add_item("prod_1", 1)
    assert cart.get_total("WELCOME10") == 27000.0
    assert cart.get_total("HALF50") == 15000.0


def test_get_total_invalid_promo(cart):
    cart.add_item("prod_1", 1)
    with pytest.raises(ValueError):
        cart.get_total("INVALID_CODE")