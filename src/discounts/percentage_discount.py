from typing import List, Optional

from src.discounts.base_discount import Discount
from src.domain.entities import CartItem
from src.domain.value_objects import Money


class PercentageDiscount(Discount):
    """Percentage discount: -X% per product."""

    def __init__(
        self, percentage: float, applicable_products: Optional[List[str]] = None
    ):
        """
        Initialize percentage discount.

        Args:
            percentage: Discount percentage (e.g., 10 for 10%)
            applicable_products: Optional product codes
        """
        super().__init__(applicable_products)
        if not 0 <= percentage <= 100:
            raise ValueError("Percentage must be between 0 and 100")
        self.percentage = percentage

    def calculate_discount(self, cart_item: CartItem) -> Money:
        """Calculate: percentage of subtotal."""
        if not self.applies_to(cart_item):
            return Money.zero(cart_item.price.currency)

        subtotal = cart_item.subtotal()
        discount_amount = int(subtotal.amount * self.percentage / 100)
        return Money(discount_amount, subtotal.currency)

    def __repr__(self) -> str:
        products = (
            "all"
            if self._applicable_products is None
            else str(self._applicable_products)
        )
        return f"PercentageDiscount(-{self.percentage}%, products={products})"
