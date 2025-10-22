import pytest

from src.domain.value_objects import Money


class TestMoney:
    """Test Money value object."""

    def test_immutable(self):
        """Money should be immutable."""
        money = Money(100, "EUR")
        with pytest.raises(Exception):
            money.amount = 200

    def test_operations(self):
        """Test basic Money operations."""
        m1 = Money(100, "EUR")
        m2 = Money(50, "EUR")

        assert m1.add(m2).amount == 150
        assert m1.subtract(m2).amount == 50
        assert m1.multiply(3).amount == 300
