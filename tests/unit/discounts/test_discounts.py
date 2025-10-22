from src.discounts import FixedDiscount, PercentageDiscount, VolumeDiscount
from src.domain.entities import CartItem
from src.domain.value_objects import Money


class TestDiscounts:
    """Test discount policies."""

    def test_fixed_discount(self):
        """Test fixed discount."""
        discount = FixedDiscount(10, "EUR")
        item = CartItem("PROD", Money(100, "EUR"), 2)
        result = discount.calculate_discount(item)
        assert result.amount == 20  # 10 * 2

    def test_percentage_discount(self):
        """Test percentage discount."""
        discount = PercentageDiscount(10)
        item = CartItem("PROD", Money(100, "EUR"), 2)
        result = discount.calculate_discount(item)
        assert result.amount == 20  # 10% of 200

    def test_volume_discount(self):
        """Test volume discount."""
        discount = VolumeDiscount(100, "EUR", min_quantity=10)

        # Meets threshold
        item1 = CartItem("PROD", Money(50, "EUR"), 15)
        assert discount.calculate_discount(item1).amount == 100

        # Doesn't meet threshold
        item2 = CartItem("PROD", Money(50, "EUR"), 5)
        assert discount.calculate_discount(item2).amount == 0

    def test_product_specific(self):
        """Test product-specific discounts."""
        discount = FixedDiscount(10, "EUR", applicable_products=["PROD1"])

        item1 = CartItem("PROD1", Money(100, "EUR"), 1)
        assert discount.calculate_discount(item1).amount == 10

        item2 = CartItem("PROD2", Money(100, "EUR"), 1)
        assert discount.calculate_discount(item2).amount == 0
