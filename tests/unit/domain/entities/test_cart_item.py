from src.domain.entities import CartItem
from src.domain.value_objects import Money


class TestCartItem:
    """Test CartItem entity."""

    def test_creation(self):
        """Test basic CartItem creation."""
        item = CartItem("PROD", Money(100, "EUR"), 2)
        assert item.code == "PROD"
        assert item.quantity == 2
        assert str(item) == "CartItem(code='PROD', price=100 EUR, quantity=2)"

    def test_subtotal(self):
        """Test subtotal calculation."""
        item = CartItem("PROD", Money(50, "EUR"), 3)
        assert item.subtotal().amount == 150
