"""Order handling for Kestrel Supply, a fictional outdoor-gear shop."""

from dataclasses import dataclass, field


@dataclass
class LineItem:
    sku: str
    name: str
    unit_price: float
    quantity: int


@dataclass
class Order:
    order_id: str
    customer_id: str
    items: list[LineItem] = field(default_factory=list)
    status: str = "open"  # open, shipped, refunded

    def total(self) -> float:
        """Total price of the order."""
        # BUG (on purpose): ignores quantity
        return round(sum(item.unit_price for item in self.items), 2)


def apply_discount(order: Order, percent: float) -> float:
    """Return the order total after a percentage discount (0-100)."""
    if percent < 0 or percent > 100:
        raise ValueError("percent must be between 0 and 100")
    return round(order.total() * (1 - percent / 100), 2)


def refund(order: Order, amount: float) -> str:
    """Refund part or all of an order. Returns a confirmation message."""
    if amount <= 0:
        raise ValueError("amount must be positive")
    if amount > order.total():
        raise ValueError("cannot refund more than the order total")
    order.status = "refunded"
    return f"Refunded ${amount:.2f} on order {order.order_id}"
