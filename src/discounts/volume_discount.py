from typing import List, Optional

from src.discounts.base_discount import Discount
from src.domain.entities import CartItem
from src.domain.value_objects import Money


class VolumeDiscount(Discount):
    """Volume discount: -X currency if quantity >= N."""

    def __init__(
        self,
        amount: int,
        currency: str,
        min_quantity: int,
        applicable_products: Optional[List[str]] = None,
    ):
        """
        Initialize volume discount.

        Args:
            amount: Discount amount for cart line
            currency: Currency code
            min_quantity: Minimum quantity to trigger discount
            applicable_products: Optional product codes
        """
        super().__init__(applicable_products)
        if min_quantity < 1:
            raise ValueError("Minimum quantity must be at least 1")
        self.amount = amount
        self.currency = currency
        self.min_quantity = min_quantity

    def calculate_discount(self, cart_item: CartItem) -> Money:
        """Calculate: fixed amount if quantity >= min_quantity."""
        if not self.applies_to(cart_item):
            return Money.zero(cart_item.price.currency)

        if self.currency != cart_item.price.currency:
            return Money.zero(cart_item.price.currency)

        if cart_item.quantity < self.min_quantity:
            return Money.zero(cart_item.price.currency)

        discount = Money(self.amount, self.currency)

        return self._apply_business_rules(discount, cart_item)

    def __repr__(self) -> str:
        products = (
            "all"
            if self._applicable_products is None
            else str(self._applicable_products)
        )
        return f"VolumeDiscount(-{self.amount} {self.currency} if >={self.min_quantity}, products={products})"
