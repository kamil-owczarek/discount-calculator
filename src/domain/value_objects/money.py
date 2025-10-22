from dataclasses import dataclass
from typing import Self


@dataclass(frozen=True)
class Money:
    """
    Immutable Value Object representing monetary value.
    """

    amount: int
    currency: str

    def __post_init__(self) -> None:
        """Validate invariants."""
        if self.amount < 0:
            raise ValueError("Money amount cannot be negative")
        if len(self.currency) != 3:
            raise ValueError("Currency must be a 3-letter code (e.g., EUR, USD)")

    def add(self, other: Self) -> Self:
        """Add two Money values."""
        self._validate_same_currency(other)
        return Money(self.amount + other.amount, self.currency)

    def subtract(self, other: Self) -> Self:
        """Subtract money."""
        self._validate_same_currency(other)
        if self.amount < other.amount:
            raise ValueError("Cannot subtract - would result in negative money")
        return Money(self.amount - other.amount, self.currency)

    def multiply(self, factor: int) -> Self:
        """Multiply money by a factor."""
        if factor < 0:
            raise ValueError("Cannot multiply by negative factor")
        return Money(self.amount * factor, self.currency)

    def min(self, other: Self) -> Self:
        """Return minimum of two Money values."""
        self._validate_same_currency(other)
        return self if self.amount <= other.amount else other

    def _validate_same_currency(self, other: Self) -> None:
        """Validate currencies match."""
        if self.currency != other.currency:
            raise ValueError(f"Currency mismatch: {self.currency} vs {other.currency}")

    @staticmethod
    def zero(currency: str) -> "Money":
        """Create zero Money value."""
        return Money(0, currency)

    def __str__(self) -> str:
        return f"{self.amount} {self.currency}"
