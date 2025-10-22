from typing import List, Optional

from src.discounts.base_discount import Discount
from src.domain.entities import CartItem
from src.domain.value_objects import Money


class FixedDiscount(Discount):
    """Fixed discount: -X currency per product."""

    def __init__(
        self,
        amount: int,
        currency: str,
        applicable_products: Optional[List[str]] = None,
    ):
        """
        Initialize fixed discount.

        Args:
            amount: Discount amount per product
            currency: Currency code
            applicable_products: Optional product codes
        """
        super().__init__(applicable_products)
        self.amount = amount
        self.currency = currency

    def calculate_discount(self, cart_item: CartItem) -> Money:
        """Calculate: discount_amount * quantity (capped at subtotal)."""
        if not self.applies_to(cart_item):
            return Money.zero(cart_item.price.currency)

        if self.currency != cart_item.price.currency:
            return Money.zero(cart_item.price.currency)

        total_discount = Money(self.amount, self.currency).multiply(cart_item.quantity)

        return self._apply_business_rules(total_discount, cart_item)

    def __repr__(self) -> str:
        products = (
            "all"
            if self._applicable_products is None
            else str(self._applicable_products)
        )
        return f"FixedDiscount(-{self.amount} {self.currency}, products={products})"
