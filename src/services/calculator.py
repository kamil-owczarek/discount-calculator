from typing import List

from src.discounts import Discount
from src.domain.entities import CartItem
from src.domain.value_objects import Money


class Calculator:
    """
    Calculator that applies discounts to cart items.
    """

    def __init__(self, discounts: List[Discount]):
        """
        Initialize calculator with available discounts.

        Args:
            discounts: List of available discounts
        """
        self.discounts = discounts

    def calculate_total(self, cart_items: List[CartItem]) -> Money:
        """
        Apply discounts to cart items and return total.

        For each cart line, selects the best discount (highest savings).
        Only one discount applies per cart line.

        Args:
            cart_items: List of cart items

        Returns:
            Total value after applying best discounts

        Raises:
            ValueError: If cart items have different currencies
        """
        if not cart_items:
            return Money.zero("EUR")

        currency = self._check_currency(cart_items)
        total = Money.zero(currency)

        for item in cart_items:
            best_discount = self._find_best_discount(item)
            final_price = item.subtotal().subtract(best_discount)
            total = total.add(final_price)

        return total

    def _check_currency(self, cart_items: List[CartItem]) -> str:
        """
        Check if all cart items use the same currency.

        Args:
            cart_items: List of cart items

        Returns:
            Currency of all cart items

        Raises:
            ValueError: If cart items have different currencies
        """
        currencies = {item.price.currency for item in cart_items}

        if len(currencies) > 1:
            raise ValueError(
                f"All cart items must use the same currency. Found: {currencies}"
            )
        return currencies.pop()

    def _find_best_discount(self, cart_item: CartItem) -> Money:
        """
        Find the best applicable discount for a cart item.

        Selects the discount that provides maximum savings.

        Args:
            cart_item: Cart item to find discount for

        Returns:
            Best discount amount (or zero if no discount applies)
        """
        best_discount = Money.zero(cart_item.price.currency)

        for discount in self.discounts:
            if discount.applies_to(cart_item):
                discount_amount = discount.calculate_discount(cart_item)
                if discount_amount.amount > best_discount.amount:
                    best_discount = discount_amount

        return best_discount
