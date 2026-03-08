┌─────────────────────────────┐
│          Customer           │
├─────────────────────────────┤
│ - name: str                 │
│ - purchase_history: list    │
├─────────────────────────────┤
│ + verify_user(): bool       │
└──────────────┬──────────────┘
               │ places
               ▼
┌─────────────────────────────┐       ┌─────────────────────────────┐
│            Order            │       │          MenuItem           │
├─────────────────────────────┤       ├─────────────────────────────┤
│ - customer: Customer        │       │ - name: str                 │
│ - items: list[MenuItem]     │◆──────│ - price: float              │
├─────────────────────────────┤       │ - category: str             │
│ + compute_total(): float    │       │ - popularity_rating: float  │
└─────────────────────────────┘       └──────────────▲──────────────┘
                                                     │ contains
                                      ┌──────────────┴──────────────┐
                                      │            Menu             │
                                      ├─────────────────────────────┤
                                      │ - items: list[MenuItem]     │
                                      ├─────────────────────────────┤
                                      │ + filter_by_category(): list│
                                      └─────────────────────────────┘
Relationships:

Menu aggregates MenuItem (holds the full catalog)
Order aggregates MenuItem (holds selected items)
Customer associates with Order (places orders, history tracked)
Legend: ◆ = aggregation, ▲ = composition/aggregation direction