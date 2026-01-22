"""
Guide to Extending the Functional Programming Framework

This file demonstrates how to create your own custom filters
and extend the framework for your specific use cases.
"""

from dataclasses import dataclass
from typing import Any, Dict, List, Optional
from datetime import datetime, timedelta
from punctional import Filter, Functional, fint, fstr


# ============================================
# 1. Creating Simple Filters
# ============================================

class Increment(Filter[int, int]):
    """Increment a number by 1."""
    
    def apply(self, value: int) -> int:
        return value + 1


class Decrement(Filter[int, int]):
    """Decrement a number by 1."""
    
    def apply(self, value: int) -> int:
        return value - 1


def example_simple_filters():
    print("\n1. Simple Filters:")
    print("   5 | Increment() =", fint(5) | Increment())
    print("   5 | Decrement() =", fint(5) | Decrement())


# ============================================
# 2. Parameterized Filters
# ============================================

class Repeat(Filter[str, str]):
    """Repeat a string n times with optional separator."""
    
    def __init__(self, times: int, separator: str = ""):
        self.times = times
        self.separator = separator
    
    def apply(self, value: str) -> str:
        return self.separator.join([value] * self.times)


class Pad(Filter[str, str]):
    """Pad a string to a certain width."""
    
    def __init__(self, width: int, fill_char: str = " ", align: str = "left"):
        self.width = width
        self.fill_char = fill_char
        self.align = align
    
    def apply(self, value: str) -> str:
        if self.align == "left":
            return value.ljust(self.width, self.fill_char)
        elif self.align == "right":
            return value.rjust(self.width, self.fill_char)
        else:  # center
            return value.center(self.width, self.fill_char)


def example_parameterized_filters():
    print("\n2. Parameterized Filters:")
    print("   'ha' | Repeat(3, '-') =", fstr("ha") | Repeat(3, "-"))
    print("   'test' | Pad(10, '.', 'right') =", fstr("test") | Pad(10, ".", "right"))


# ============================================
# 3. Stateful Filters
# ============================================

class Counter(Filter[Any, int]):
    """Count how many times the filter has been applied."""
    
    def __init__(self):
        self.count = 0
    
    def apply(self, value: Any) -> int:
        self.count += 1
        return self.count
    
    def reset(self):
        """Reset the counter."""
        self.count = 0


class Accumulator(Filter[int, int]):
    """Accumulate values over multiple applications."""
    
    def __init__(self, initial: int = 0):
        self.total = initial
    
    def apply(self, value: int) -> int:
        self.total += value
        return self.total


def example_stateful_filters():
    print("\n3. Stateful Filters:")
    
    counter = Counter()
    print("   Counter on 'a':", counter("a"))
    print("   Counter on 'b':", counter("b"))
    print("   Counter on 'c':", counter("c"))
    
    acc = Accumulator()
    print("   Accumulator(5):", acc(5))
    print("   Accumulator(10):", acc(10))
    print("   Accumulator(3):", acc(3))


# ============================================
# 4. Domain-Specific Filters (Date/Time)
# ============================================

class AddDays(Filter[datetime, datetime]):
    """Add days to a datetime."""
    
    def __init__(self, days: int):
        self.days = days
    
    def apply(self, value: datetime) -> datetime:
        return value + timedelta(days=self.days)


class FormatDate(Filter[datetime, str]):
    """Format a datetime as a string."""
    
    def __init__(self, format_string: str = "%Y-%m-%d"):
        self.format_string = format_string
    
    def apply(self, value: datetime) -> str:
        return value.strftime(self.format_string)


class IsWeekend(Filter[datetime, bool]):
    """Check if a date falls on a weekend."""
    
    def apply(self, value: datetime) -> bool:
        return value.weekday() >= 5  # Saturday = 5, Sunday = 6


def example_datetime_filters():
    print("\n4. Date/Time Filters:")
    
    # Note: datetime is not wrapped in Functional, so we use direct application
    today = datetime(2026, 1, 21)
    
    # Add days
    future = AddDays(7).apply(today)
    print(f"   {today.date()} + 7 days = {future.date()}")
    
    # Format date
    formatted = FormatDate("%B %d, %Y").apply(today)
    print(f"   Formatted: {formatted}")
    
    # Check weekend
    is_weekend = IsWeekend().apply(today)
    print(f"   Is {today.strftime('%A')} a weekend? {is_weekend}")


# ============================================
# 5. Complex Domain Objects with Filters
# ============================================

@dataclass
class Product(Functional):
    """A product in an e-commerce system."""
    name: str
    price: float
    quantity: int
    category: str


class ApplyDiscount(Filter[Product, Product]):
    """Apply a percentage discount to a product."""
    
    def __init__(self, percentage: float):
        self.percentage = percentage
    
    def apply(self, product: Product) -> Product:
        discounted_price = product.price * (1 - self.percentage / 100)
        return Product(
            product.name,
            round(discounted_price, 2),
            product.quantity,
            product.category
        )


class UpdateStock(Filter[Product, Product]):
    """Update product stock quantity."""
    
    def __init__(self, delta: int):
        self.delta = delta
    
    def apply(self, product: Product) -> Product:
        new_quantity = max(0, product.quantity + self.delta)
        return Product(
            product.name,
            product.price,
            new_quantity,
            product.category
        )


class CalculateTotal(Filter[Product, float]):
    """Calculate total value of product (price * quantity)."""
    
    def apply(self, product: Product) -> float:
        return product.price * product.quantity


class IsInCategory(Filter[Product, bool]):
    """Check if product is in a specific category."""
    
    def __init__(self, category: str):
        self.category = category
    
    def apply(self, product: Product) -> bool:
        return product.category.lower() == self.category.lower()


class IsLowStock(Filter[Product, bool]):
    """Check if product stock is below threshold."""
    
    def __init__(self, threshold: int = 10):
        self.threshold = threshold
    
    def apply(self, product: Product) -> bool:
        return product.quantity < self.threshold


def example_domain_objects():
    print("\n5. Domain Object Filters:")
    
    product = Product("Laptop", 999.99, 15, "Electronics")
    print(f"   Original: {product.name} - ${product.price} x {product.quantity}")
    
    # Apply 20% discount
    discounted = product | ApplyDiscount(20)
    print(f"   After 20% discount: ${discounted.price}")
    
    # Update stock (sell 5 units)
    updated = discounted | UpdateStock(-5)
    print(f"   After selling 5 units: {updated.quantity} remaining")
    
    # Calculate total value
    total = CalculateTotal().apply(updated)
    print(f"   Total inventory value: ${total:.2f}")
    
    # Check category
    is_electronics = IsInCategory("Electronics").apply(updated)
    print(f"   Is Electronics? {is_electronics}")
    
    # Check low stock
    is_low = IsLowStock(15).apply(updated)
    print(f"   Is low stock (< 15)? {is_low}")


# ============================================
# 6. Validation Filters
# ============================================

class ValidateLength(Filter[str, bool]):
    """Validate string length is within bounds."""
    
    def __init__(self, min_length: int = 0, max_length: int = float('inf')):
        self.min_length = min_length
        self.max_length = max_length
    
    def apply(self, value: str) -> bool:
        return self.min_length <= len(value) <= self.max_length


class ValidatePattern(Filter[str, bool]):
    """Validate string matches a pattern (simple contains check)."""
    
    def __init__(self, pattern: str):
        self.pattern = pattern
    
    def apply(self, value: str) -> bool:
        return self.pattern in value


class ValidateRange(Filter[float, bool]):
    """Validate number is within range."""
    
    def __init__(self, min_val: float = float('-inf'), max_val: float = float('inf')):
        self.min_val = min_val
        self.max_val = max_val
    
    def apply(self, value: float) -> bool:
        return self.min_val <= value <= self.max_val


def example_validation_filters():
    print("\n6. Validation Filters:")
    
    # Validate length
    valid = ValidateLength(5, 10).apply("hello")
    print(f"   'hello' has length 5-10? {valid}")
    
    # Validate pattern
    valid = ValidatePattern("@").apply("user@example.com")
    print(f"   'user@example.com' contains @? {valid}")
    
    # Validate range
    valid = ValidateRange(0, 100).apply(42)
    print(f"   42 is in range [0, 100]? {valid}")


# ============================================
# 7. Transformation Filters
# ============================================

class ExtractDomain(Filter[str, str]):
    """Extract domain from email address."""
    
    def apply(self, value: str) -> str:
        if "@" in value:
            return value.split("@")[1]
        return ""


class ParseInt(Filter[str, Optional[int]]):
    """Parse string to integer, return None if invalid."""
    
    def apply(self, value: str) -> Optional[int]:
        try:
            return int(value)
        except ValueError:
            return None


class FirstWord(Filter[str, str]):
    """Extract first word from a string."""
    
    def apply(self, value: str) -> str:
        words = value.split()
        return words[0] if words else ""


class Reverse(Filter[str, str]):
    """Reverse a string."""
    
    def apply(self, value: str) -> str:
        return value[::-1]


def example_transformation_filters():
    print("\n7. Transformation Filters:")
    
    # Extract domain
    domain = ExtractDomain().apply("user@example.com")
    print(f"   Domain from 'user@example.com': {domain}")
    
    # Parse int
    number = ParseInt().apply("42")
    print(f"   Parse '42' to int: {number}")
    
    invalid = ParseInt().apply("not a number")
    print(f"   Parse 'not a number' to int: {invalid}")
    
    # First word
    first = FirstWord().apply("Hello World!")
    print(f"   First word of 'Hello World!': {first}")
    
    # Reverse
    reversed_str = Reverse().apply("hello")
    print(f"   Reverse 'hello': {reversed_str}")


# ============================================
# 8. Collection Filters
# ============================================

class Length(Filter[List, int]):
    """Get length of a collection."""
    
    def apply(self, value: List) -> int:
        return len(value)


class Sum(Filter[List[float], float]):
    """Sum a list of numbers."""
    
    def apply(self, values: List[float]) -> float:
        return sum(values)


class Average(Filter[List[float], float]):
    """Calculate average of a list of numbers."""
    
    def apply(self, values: List[float]) -> float:
        return sum(values) / len(values) if values else 0.0


class Sort(Filter[List, List]):
    """Sort a list."""
    
    def __init__(self, reverse: bool = False):
        self.reverse = reverse
    
    def apply(self, values: List) -> List:
        return sorted(values, reverse=self.reverse)


class Unique(Filter[List, List]):
    """Get unique elements from a list (preserving order)."""
    
    def apply(self, values: List) -> List:
        seen = set()
        result = []
        for item in values:
            if item not in seen:
                seen.add(item)
                result.append(item)
        return result


def example_collection_filters():
    print("\n8. Collection Filters:")
    
    numbers = [3, 1, 4, 1, 5, 9, 2, 6, 5, 3]
    
    # Length
    length = Length().apply(numbers)
    print(f"   Length of {numbers}: {length}")
    
    # Sum
    total = Sum().apply(numbers)
    print(f"   Sum: {total}")
    
    # Average
    avg = Average().apply(numbers)
    print(f"   Average: {avg:.2f}")
    
    # Sort
    sorted_nums = Sort().apply(numbers)
    print(f"   Sorted: {sorted_nums}")
    
    # Unique
    unique_nums = Unique().apply(numbers)
    print(f"   Unique: {unique_nums}")


# ============================================
# Main Example Runner
# ============================================

def main():
    print("\n" + "="*60)
    print("EXTENDING THE FUNCTIONAL PROGRAMMING FRAMEWORK")
    print("="*60)
    
    example_simple_filters()
    example_parameterized_filters()
    example_stateful_filters()
    example_datetime_filters()
    example_domain_objects()
    example_validation_filters()
    example_transformation_filters()
    example_collection_filters()
    
    print("\n" + "="*60)
    print("Extension examples completed!")
    print("\nKey Takeaways:")
    print("1. Filters are just classes with an apply() method")
    print("2. Make filters composable and single-purpose")
    print("3. Use __init__ for parameterization")
    print("4. Stateful filters can track data across applications")
    print("5. Domain-specific filters make code more readable")
    print("="*60 + "\n")


if __name__ == "__main__":
    main()
