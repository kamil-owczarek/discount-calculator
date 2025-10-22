# E-Commerce Discount Calculator

A flexible, extensible discount calculator system.

---

## Table of Contents

- [Features](#features)
- [Installation](#installation)
- [Quick Start](#quick-start)
- [Usage Examples](#usage-examples)
- [Discount Types](#discount-types)
- [Business Rules](#business-rules)
- [Testing](#testing)
- [Project Structure](#project-structure)

---

## Features

- **Three Discount Types**: Fixed, Percentage, and Volume discounts
- **Product-Specific Discounts**: Apply to specific products or all products
- **Automatic Best Discount Selection**: Maximizes customer savings per cart line

---

## Installation

### Prerequisites

- Python 3.13 or higher
- Poetry (recommended) or pip

### Using Poetry

```bash
# Clone the repository
git clone https://github.com/kamil-owczarek/discount-calculator.git
cd discount-calculator

# Install dependencies
poetry install --with=test

# Activate virtual environment
poetry env activate
```

---

## Quick Start

Create a file `main.py` in the project root directory and add the following code:

```python
from src.domain.value_objects import Money
from src.domain.entities import CartItem
from src.discounts import FixedDiscount, PercentageDiscount, VolumeDiscount
from src.services import Calculator

# Step 1: Create discount rules
discounts = [
    FixedDiscount(100, "EUR"),                      # -100 EUR per product
    PercentageDiscount(10),                         # -10% off
    VolumeDiscount(150, "EUR", min_quantity=5)      # -150 EUR if buying 5+
]

# Step 2: Initialize calculator
calculator = Calculator(discounts)

# Step 3: Create cart items
items = [
    CartItem("LAPTOP", Money(1500, "EUR"), 1),
    CartItem("MOUSE", Money(50, "EUR"), 2),
]

# Step 4: Calculate total (best discount applied automatically)
total = calculator.calculate_total(items)
print(f"Total after discounts: {total}")  # 1440 EUR
```

Run the script:

```bash
python main.py
```

---

## Usage Examples

### Example 1: Product-Specific Discounts

```python
# Different discounts for different products
discounts = [
    FixedDiscount(200, "EUR", applicable_products=["LAPTOP"]),
    PercentageDiscount(15, applicable_products=["ACCESSORY"]),
    PercentageDiscount(5)  # General 5% for everything else
]

calculator = Calculator(discounts)

items = [
    CartItem("LAPTOP", Money(1500, "EUR"), 1),      # Gets 200 EUR off
    CartItem("ACCESSORY", Money(100, "EUR"), 3),    # Gets 15% off (45 EUR)
    CartItem("BOOK", Money(20, "EUR"), 2),          # Gets 5% off (2 EUR)
]

total = calculator.calculate_total(items)
# Total: (1500-200) + (300-45) + (40-2) = 1593 EUR
```

### Example 2: Volume Discounts for Bulk Purchases

```python
discounts = [
    VolumeDiscount(100, "EUR", min_quantity=10),  # Bulk discount
    PercentageDiscount(10)                         # Regular discount
]

calculator = Calculator(discounts)

items = [
    CartItem("WIDGET", Money(25, "EUR"), 15),  # 15 items → volume discount applies!
    CartItem("GADGET", Money(30, "EUR"), 5),   # 5 items → percentage discount applies
]

total = calculator.calculate_total(items)
# WIDGET: 375 - 100 = 275 EUR (volume discount is better)
# GADGET: 150 - 15 = 135 EUR (percentage discount)
# Total: 410 EUR
```

### Example 3: Best Discount Automatic Selection

```python
# Multiple overlapping discounts
discounts = [
    FixedDiscount(50, "EUR"),                       # Would save 100 EUR total (50*2)
    PercentageDiscount(20),                         # Would save 120 EUR (20% of 600)
    VolumeDiscount(150, "EUR", min_quantity=2),    # Would save 150 EUR (best!)
]

calculator = Calculator(discounts)
items = [CartItem("PRODUCT", Money(300, "EUR"), 2)]  # 600 EUR total

total = calculator.calculate_total(items)
# Calculator automatically selects volume discount (150 EUR off)
# Total: 450 EUR
```

---

## Discount Types

### 1. Fixed Discount

**Description**: Applies a fixed monetary amount discount per product.

```python
FixedDiscount(amount: int, currency: str, applicable_products: Optional[List[str]] = None)
```

**Parameters**:
- `amount`: Discount amount per product (in currency base units)
- `currency`: Currency code (e.g., "EUR", "USD")
- `applicable_products`: Optional list of product codes (None = applies to all)

**Example**:
```python
# 100 EUR off per laptop
FixedDiscount(100, "EUR", applicable_products=["LAPTOP"])
```

### 2. Percentage Discount

**Description**: Applies a percentage discount to the cart line total.

```python
PercentageDiscount(percentage: float, applicable_products: Optional[List[str]] = None)
```

**Parameters**:
- `percentage`: Discount percentage (0-100)
- `applicable_products`: Optional list of product codes (None = applies to all)

**Example**:
```python
# 15% off all accessories
PercentageDiscount(15, applicable_products=["ACCESSORY"])
```

### 3. Volume Discount

**Description**: Applies a fixed discount when minimum quantity threshold is met.

```python
VolumeDiscount(amount: int, currency: str, min_quantity: int, applicable_products: Optional[List[str]] = None)
```

**Parameters**:
- `amount`: Discount amount for the entire cart line
- `currency`: Currency code
- `min_quantity`: Minimum quantity to trigger the discount
- `applicable_products`: Optional list of product codes

**Example**:
```python
# 100 EUR off if buying 10 or more widgets
VolumeDiscount(100, "EUR", min_quantity=10, applicable_products=["WIDGET"])
```

---

## Business Rules

### Rule 1: Only One Discount Per Cart Line

For each cart line (product + quantity), **only one discount is applied** - the one that provides maximum savings.

```python
# Example: Both discounts apply, but only the better one is used
discounts = [
    FixedDiscount(50, "EUR"),    # Would save 50 EUR
    PercentageDiscount(20),       # Would save 60 EUR (20% of 300)
]
# Result: Percentage discount is applied (better for customer)
```

### Rule 2: Discounts Cannot Make Items Free

**Critical Business Rule**: If a discount would make an item completely free (0 EUR), **no discount is applied** instead.

```python
# Example: Discount equals or exceeds price
item = CartItem("PROD", Money(100, "EUR"), 1)
discount = FixedDiscount(100, "EUR")  # Would make it free

# Result: No discount applied, item costs 100 EUR (not 0 EUR)
```

**Rationale**: Prevents accidentally giving products away for free due to misconfigured discounts.

### Rule 3: Currency Consistency

All cart items must use the **same currency**. Mixed currencies will raise a `ValueError`.

```python
# This will raise ValueError
items = [
    CartItem("PROD1", Money(100, "EUR"), 1),
    CartItem("PROD2", Money(50, "USD"), 1),  # Different currency!
]
```

---

## Testing

### Run Tests

```bash
# Run all tests
pytest tests/unit/ -v

# Run with coverage
pytest tests/unit/ --cov=src --cov-report=html

# Run specific test file
pytest tests/unit/services/test_calculator.py -v
```

### Test Structure

```
tests/
└── unit/
    ├── domain/
    │   ├── value_objects/
    │   │   └── test_money.py
    │   └── entities/
    │       └── test_cart_item.py
    ├── discounts/
    │   └── test_discounts.py
    └── services/
        └── test_calculator.py
```

### Test Coverage

Tests cover:
- All discount types
- Product-specific discounts
- Best discount selection
- Business rule enforcement
- Edge cases (empty cart, currency mismatch, free items)
- Money value object operations
- Cart item calculations

---

## Project Structure

```
discount-calculator/
├── src/
│   ├── domain/
│   │   ├── value_objects/
│   │   │   ├── __init__.py
│   │   │   └── money.py
│   │   └── entities/
│   │       ├── __init__.py
│   │       └── cart_item.py
│   ├── discounts/
│   │   ├── __init__.py
│   │   ├── base_discount.py
│   │   ├── fixed_discount.py
│   │   ├── percentage_discount.py
│   │   └── volume_discount.py
│   └── services/
│       ├── __init__.py
│       └── calculator.py
├── tests/
│   └── unit/
│       ├── domain/
│       ├── discounts/
│       └── services/
├── pyproject.toml
├── poetry.lock
├── README.md
└── .gitignore
```

---

## Author

**Kamil Owczarek**
- Email: kamil.owczarek03@gmail.com
- GitHub: [@kamil-owczarek](https://github.com/kamil-owczarek)
