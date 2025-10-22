from src.discounts import FixedDiscount, PercentageDiscount, VolumeDiscount
from src.domain.entities import CartItem
from src.domain.value_objects import Money
from src.services import Calculator


class TestCalculator:
    """Test Calculator."""

    def test_no_discounts(self):
        """Test with no discounts."""
        calculator = Calculator([])
        items = [CartItem("PROD", Money(100, "EUR"), 2)]
        total = calculator.calculate_total(items)
        assert total.amount == 200

    def test_single_discount(self):
        """Test with single discount."""
        calculator = Calculator([PercentageDiscount(10)])
        items = [CartItem("PROD", Money(100, "EUR"), 2)]
        total = calculator.calculate_total(items)
        assert total.amount == 180

    def test_best_discount_selected(self):
        """Test that best discount is selected."""
        discounts = [
            FixedDiscount(10, "EUR"),
            PercentageDiscount(15),
        ]
        calculator = Calculator(discounts)
        items = [CartItem("PROD", Money(100, "EUR"), 2)]
        total = calculator.calculate_total(items)
        assert total.amount == 170

    def test_multiple_items(self):
        """Test with multiple items."""
        discounts = [
            FixedDiscount(20, "EUR", applicable_products=["PROD1"]),
            PercentageDiscount(10, applicable_products=["PROD2"]),
        ]
        calculator = Calculator(discounts)
        items = [
            CartItem("PROD1", Money(100, "EUR"), 2),
            CartItem("PROD2", Money(50, "EUR"), 2),
        ]
        total = calculator.calculate_total(items)
        assert total.amount == 250

    def test_volume_discount_scenario(self):
        """Test realistic volume discount scenario."""
        discounts = [
            VolumeDiscount(100, "EUR", min_quantity=10),
            PercentageDiscount(5),
        ]
        calculator = Calculator(discounts)
        items = [
            CartItem("WIDGET", Money(20, "EUR"), 15),
        ]
        total = calculator.calculate_total(items)
        assert total.amount == 200

    def test_empty_cart(self):
        """Test with empty cart."""
        calculator = Calculator([PercentageDiscount(10)])
        total = calculator.calculate_total([])
        assert total.amount == 0
        assert total.currency == "EUR"

    def test_currency_mismatch(self):
        """Test that mixed currencies raise error."""
        calculator = Calculator([])
        items = [
            CartItem("PROD1", Money(100, "EUR"), 1),
            CartItem("PROD2", Money(50, "USD"), 1),
        ]
        try:
            calculator.calculate_total(items)
            assert False, "Should have raised ValueError"
        except ValueError as e:
            assert "same currency" in str(e).lower()

    def test_discount_cannot_make_item_free(self):
        """Test business rule: discount can't make item completely free."""
        discounts = [FixedDiscount(100, "EUR")]
        calculator = Calculator(discounts)
        items = [CartItem("PROD", Money(30, "EUR"), 3)]
        total = calculator.calculate_total(items)
        assert total.amount == 90

    def test_discount_exactly_equals_price(self):
        """Test when discount exactly equals item price."""
        discounts = [FixedDiscount(50, "EUR")]
        calculator = Calculator(discounts)
        items = [CartItem("PROD", Money(50, "EUR"), 1)]
        total = calculator.calculate_total(items)
        assert total.amount == 50

    def test_no_applicable_discount(self):
        """Test when no discount applies to any item."""
        discounts = [
            FixedDiscount(10, "EUR", applicable_products=["OTHER"]),
        ]
        calculator = Calculator(discounts)
        items = [CartItem("PROD", Money(100, "EUR"), 2)]
        total = calculator.calculate_total(items)
        assert total.amount == 200
