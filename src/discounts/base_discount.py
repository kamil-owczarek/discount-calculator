from abc import ABC, abstractmethod
from typing import List, Optional

from src.domain.entities import CartItem
from src.domain.value_objects import Money


class Discount(ABC):
    """
    Abstract base class for all discount types.
    """

    def __init__(self, applicable_products: Optional[List[str]] = None):
        """
        Initialize discount.

        Args:
            applicable_products: Product codes this discount applies to.
                                If None, applies to all products.
        """
        self._applicable_products = applicable_products

    def applies_to(self, cart_item: CartItem) -> bool:
        """Check if discount applies to cart item."""
        if self._applicable_products is None:
            return True
        return cart_item.code in self._applicable_products

    @abstractmethod
    def calculate_discount(self, cart_item: CartItem) -> Money:
        """
        Calculate discount amount for cart item.

        Args:
            cart_item: Cart item to calculate discount for

        Returns:
            Discount amount as Money
        """
        pass

    def _apply_business_rules(
        self, discount_amount: Money, cart_item: CartItem
    ) -> Money:
        """
        Apply business rules to discount amount.

        Business rule: Never give items completely for free via discount.
        If discount would be >= item price, don't apply any discount.

        Args:
            discount_amount: Calculated discount amount
            cart_item: Cart item being discounted

        Returns:
            Discount amount after applying business rules
        """
        if discount_amount.amount >= cart_item.subtotal().amount:
            return Money.zero(cart_item.price.currency)

        return discount_amount
