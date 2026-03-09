from models import MenuItem, Menu, Order, Customer

# Test object attributes
menu_item = MenuItem("Spicy Burger", 9.99, "Mains", 4.7)
print(menu_item.name, menu_item.category, menu_item.price, menu_item.popularity_rating)

menu = Menu()
print(menu.items)

order = Order()
print(order.items, order.total)

customer = Customer("John Doe")
print(customer.name, customer.purchase_history)