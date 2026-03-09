from models import MenuItem, Menu

# Create MenuItem objects
burger = MenuItem("Spicy Burger", 9.99, "Mains", 4.7)
soda = MenuItem("Large Soda", 2.49, "Drinks", 3.9)
cake = MenuItem("Chocolate Cake", 5.50, "Desserts", 4.5)
water = MenuItem("Sparkling Water", 1.99, "Drinks", 4.1)

print("\nAll items:")
for item in [burger, soda, cake, water]:
    print(item.get_details())

# Create Menu object
menu = Menu()
print("\n---Before adding items---")
menu.display_all()

# Add MenuItems to Menu
menu.add_item(burger)
menu.add_item(soda)
menu.add_item(cake)
menu.add_item(water)

print("\n---After adding items---")
menu.display_all()

# Filter Menu based on categories
print("\nFiltered (Drinks):")
for item in menu.filter_by_category("Drinks"):
    print(" ", item.get_details())

print("\nFiltered (Desserts):")
for item in menu.filter_by_category("Desserts"):
    print(" ", item.get_details())

print("\nFiltered (Nonexistent):")
print(" ", menu.filter_by_category("Sushi"))