from order_service import OrderService


def test_calculate_total():
    service = OrderService()

    items = [
        {"name": "Laptop", "price": 1000},
        {"name": "Mouse", "price": 50}
    ]

    assert service.calculate_total(items) == 1050


def test_apply_discount():
    service = OrderService()

    total = service.apply_discount(1000, 20)

    assert total == 800