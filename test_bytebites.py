from models import MenuItem, Menu, Order, Customer


def test_calculate_total_with_multiple_items():
    burger = MenuItem(name="Burger", price=10.00, category="Main", popularity_rating=4.5)
    soda = MenuItem(name="Soda", price=5.00, category="Drink", popularity_rating=3.8)

    order = Order()
    order.add_item(burger)
    order.add_item(soda)

    assert order.compute_total() == 15.00


def test_order_total_is_zero_when_empty():
    order = Order()

    assert order.compute_total() == 0.0


def test_menu_filter_by_category_correct():
    menu = Menu()
    menu.add_item(MenuItem(name="Burger", price=10.00, category="Main", popularity_rating=4.5))
    menu.add_item(MenuItem(name="Soda", price=5.00, category="Drink", popularity_rating=3.8))
    menu.add_item(MenuItem(name="Fries", price=3.00, category="Main", popularity_rating=4.0))

    results = menu.filter_by_category("Main")

    assert len(results) == 2
    assert all(item.category == "Main" for item in results)


def test_menu_filter_by_category_wrong():
    menu = Menu()
    menu.add_item(MenuItem(name="Burger", price=10.00, category="Main", popularity_rating=4.5))
    menu.add_item(MenuItem(name="Soda", price=5.00, category="Drink", popularity_rating=3.8))

    results = menu.filter_by_category("Dessert")

    assert results == []
