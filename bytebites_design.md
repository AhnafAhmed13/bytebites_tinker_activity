@startuml ByteBites

class Customer {
  - name: String
  - purchaseHistory: List<Order>
  + verify(): Boolean
  + getPurchaseHistory(): List<Order>
}

class MenuItem {
  - name: String
  - price: Float
  - category: String
  - popularityRating: Float
  + getDetails(): String
}

class Menu {
  - items: List<MenuItem>
  + addItem(item: MenuItem): void
  + filterByCategory(category: String): List<MenuItem>
}

class Order {
  - items: List<MenuItem>
  - total: Float
  + addItem(item: MenuItem): void
  + computeTotal(): Float
}

Customer "1" --> "0..*" Order : purchaseHistory
Menu "1" o-- "0..*" MenuItem : contains
Order "1" o-- "1..*" MenuItem : includes

@enduml