from models import MenuItem, Menu, Order, Customer


def section(title):
    print(f"\n{'='*40}")
    print(f"  {title}")
    print(f"{'='*40}")


def check(label, result, expected):
    status = "PASS" if result == expected else "FAIL"
    print(f"  [{status}] {label}: {result}")


# ── MenuItem ─────────────────────────────────
section("MenuItem")
item = MenuItem("Spicy Burger", 9.99, "Mains", 4.7)
check("name", item.name, "Spicy Burger")
check("price", item.price, 9.99)
check("category", item.category, "Mains")
check("popularity_rating", item.popularity_rating, 4.7)
print(f"  get_details: {item.get_details()}")


# ── Menu ─────────────────────────────────────
section("Menu")
menu = Menu()
check("items empty on init", menu.items, [])

burger = MenuItem("Burger", 9.99, "Mains", 4.5)
soda   = MenuItem("Soda",   2.49, "Drinks", 3.8)
brownie = MenuItem("Brownie", 4.99, "Desserts", 4.9)
menu.add_item(burger)
menu.add_item(soda)
menu.add_item(brownie)
check("item count after add_item", len(menu.items), 3)

drinks = menu.filter_by_category("Drinks")
check("filter_by_category", len(drinks), 1)
check("filtered item name", drinks[0].name, "Soda")

print("  sort by price (asc):", [i.name for i in menu.sort_items("price")])
print("  sort by price (desc):", [i.name for i in menu.sort_items("price", ascending=False)])
print("  sort by name (asc):", [i.name for i in menu.sort_items("name")])
print("  sort by popularity_rating (desc):", [i.name for i in menu.sort_items("popularity_rating", ascending=False)])

try:
    menu.sort_items("invalid")
    print("  [FAIL] ValueError not raised")
except ValueError as e:
    print(f"  [PASS] ValueError raised: {e}")


# ── Order ─────────────────────────────────────
section("Order")
order = Order()
check("items empty on init", order.items, [])
check("total on init", order.total, 0.0)

order.add_item(burger)
order.add_item(soda)
order.add_item(brownie)
check("item count after add_item", len(order.items), 3)

total = order.compute_total()
check("compute_total", round(total, 2), round(9.99 + 2.49 + 4.99, 2))
check("total stored on order", round(order.total, 2), round(9.99 + 2.49 + 4.99, 2))


# ── Customer ──────────────────────────────────
section("Customer")
customer = Customer("John Doe")
check("name on init", customer.name, "John Doe")
check("purchase_history empty on init", customer.purchase_history, [])
check("verify() with no orders", customer.verify(), False)

customer.add_order(order)
check("purchase_history length after add_order", len(customer.purchase_history), 1)
check("verify() after adding order", customer.verify(), True)

history = customer.get_purchase_history()
check("get_purchase_history length", len(history), 1)
check("order total in history", round(history[0].total, 2), round(9.99 + 2.49 + 4.99, 2))

nameless = Customer("")
nameless.add_order(order)
check("verify() with empty name", nameless.verify(), False)
