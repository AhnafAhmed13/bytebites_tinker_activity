from models import MenuItem

burger = MenuItem("Spicy Burger", 9.99, "Mains", 4.7)
soda = MenuItem("Large Soda", 2.49, "Drinks", 3.9)
cake = MenuItem("Chocolate Cake", 5.50, "Desserts", 4.5)

for item in [burger, soda, cake]:
    print(item.get_details())