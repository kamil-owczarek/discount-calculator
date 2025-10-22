from src.domain.value_objects import Money


class CartItem:
    """
    Entity representing an item in the shopping cart.
    """

    def __init__(self, code: str, price: Money, quantity: int):
        """
        Initialize cart item.

        Args:
            code: Product code
            price: Unit price
            quantity: Number of items
        """
        if quantity < 1:
            raise ValueError("Quantity must be at least 1")
        if not code:
            raise ValueError("Product code is required")

        self.code = code
        self.price = price
        self.quantity = quantity

    def subtotal(self) -> Money:
        """Calculate subtotal (price * quantity)."""
        return self.price.multiply(self.quantity)

    def __repr__(self) -> str:
        return f"CartItem(code='{self.code}', price={self.price}, quantity={self.quantity})"
