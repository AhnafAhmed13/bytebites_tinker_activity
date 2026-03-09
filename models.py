"""ByteBites

Classes:
    Customer: A customer with a name and purchase history.
    MenuItem: A menu item with pricing, category, and popularity metadata.
    Menu: The full menu, composed of MenuItem objects.
    Order: A customer order containing MenuItem entries and a total cost.
"""


class MenuItem:
    def __init__(self, name: str, price: float, category: str, popularity_rating: float):
        self.name = name
        self.price = price
        self.category = category
        self.popularity_rating = popularity_rating

    def get_details(self) -> str:
        return f"{self.name} | {self.category} | ${self.price:.2f} | Rating: {self.popularity_rating}"


class Menu:
    def __init__(self):
        self.items: list[MenuItem] = []

    def add_item(self, item: MenuItem) -> None:
        self.items.append(item)

    def filter_by_category(self, category: str) -> list[MenuItem]:
        return [item for item in self.items if item.category == category]
    
    def sort_items(self, field: str, ascending: bool = True) -> list[MenuItem]:
        valid_fields = {"name", "price", "category", "popularity_rating"}
        if field not in valid_fields:
            raise ValueError(f"Invalid field '{field}'. Choose from {valid_fields}")
        return sorted(self.items, key=lambda item: getattr(item, field), reverse=not ascending)

    def display_all(self) -> None:
        print("Menu:")
        for item in self.items:
            print(" ", item.get_details())


class Order:
    def __init__(self):
        self.items: list[MenuItem] = []
        self.total: float = 0.0

    def add_item(self, item: MenuItem) -> None:
        self.items.append(item)

    def compute_total(self) -> float:
        self.total = sum(item.price for item in self.items)
        return self.total


class Customer:
    def __init__(self, name: str):
        self.name = name
        self.purchase_history: list[Order] = []

    def add_order(self, order: Order) -> None:
        self.purchase_history.append(order)

    def verify(self) -> bool:
        return bool(self.name) and len(self.purchase_history) > 0

    def get_purchase_history(self) -> list[Order]:
        return self.purchase_history