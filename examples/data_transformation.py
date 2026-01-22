"""
Advanced Examples and Patterns for the Functional Programming Framework
"""

from dataclasses import dataclass
from typing import List, Dict, Any
from punctional import (
    Filter, Functional, fint, fstr, ffloat,
    Add, Mult, Sub, Div, AndFilter, OrFilter, NotFilter,
    GreaterThan, LessThan, Equals, ToUpper, ToLower, Contains,
    Map, FilterList, Compose
)


# ============================================
# Example 1: Data Validation Pipeline
# ============================================

@dataclass
class Person(Functional):
    name: str
    age: int
    email: str
    salary: float


class ValidateName(Filter[Person, bool]):
    """Validate that name is not empty and has reasonable length."""
    def apply(self, person: Person) -> bool:
        return 1 <= len(person.name) <= 100


class ValidateAge(Filter[Person, bool]):
    """Validate that age is within reasonable bounds."""
    def apply(self, person: Person) -> bool:
        return 0 <= person.age <= 150


class ValidateEmail(Filter[Person, bool]):
    """Basic email validation."""
    def apply(self, person: Person) -> bool:
        return "@" in person.email and "." in person.email


class ValidateSalary(Filter[Person, bool]):
    """Validate salary is non-negative."""
    def apply(self, person: Person) -> bool:
        return person.salary >= 0


def example_validation():
    print("\n" + "="*60)
    print("Example 1: Data Validation Pipeline")
    print("="*60)
    
    # Valid person
    person1 = Person("Alice Johnson", 30, "alice@example.com", 75000.0)
    
    # Create validation pipeline
    is_valid = person1 | AndFilter(
        ValidateName(),
        ValidateAge(),
        ValidateEmail(),
        ValidateSalary()
    )
    
    print(f"Person: {person1.name}")
    print(f"Valid: {is_valid}")
    
    # Invalid person
    person2 = Person("", 30, "invalid-email", -1000.0)
    is_valid2 = person2 | AndFilter(
        ValidateName(),
        ValidateAge(),
        ValidateEmail(),
        ValidateSalary()
    )
    
    print(f"\nPerson: {person2.name or '(empty)'}")
    print(f"Valid: {is_valid2}")


# ============================================
# Example 2: Data Transformation Pipeline
# ============================================

class GetName(Filter[Person, str]):
    """Extract name from Person."""
    def apply(self, person: Person) -> str:
        return person.name


class GetAge(Filter[Person, int]):
    """Extract age from Person."""
    def apply(self, person: Person) -> int:
        return person.age


class GetSalary(Filter[Person, float]):
    """Extract salary from Person."""
    def apply(self, person: Person) -> float:
        return person.salary


class ApplyBonus(Filter[Person, Person]):
    """Apply a percentage bonus to salary."""
    def __init__(self, percentage: float):
        self.percentage = percentage
    
    def apply(self, person: Person) -> Person:
        return Person(
            person.name,
            person.age,
            person.email,
            person.salary * (1 + self.percentage / 100)
        )


class PromoteAge(Filter[Person, Person]):
    """Age the person by one year (for simulation)."""
    def apply(self, person: Person) -> Person:
        return Person(
            person.name,
            person.age + 1,
            person.email,
            person.salary
        )


def example_transformation():
    print("\n" + "="*60)
    print("Example 2: Data Transformation Pipeline")
    print("="*60)
    
    person = Person("Bob Smith", 25, "bob@example.com", 50000.0)
    print(f"Original: {person.name}, Age: {person.age}, Salary: ${person.salary:,.2f}")
    
    # Apply 10% bonus and promote age
    transformed = person | ApplyBonus(10) | PromoteAge()
    print(f"After transform: {transformed.name}, Age: {transformed.age}, Salary: ${transformed.salary:,.2f}")
    
    # Chain multiple transformations
    multi_transformed = person | ApplyBonus(10) | PromoteAge() | ApplyBonus(5)
    print(f"Multiple transforms: {multi_transformed.name}, Age: {multi_transformed.age}, Salary: ${multi_transformed.salary:,.2f}")


# ============================================
# Example 3: List Processing
# ============================================

class IsAdult(Filter[Person, bool]):
    """Check if person is an adult (18+)."""
    def apply(self, person: Person) -> bool:
        return person.age >= 18


class HighEarner(Filter[Person, bool]):
    """Check if person earns above threshold."""
    def __init__(self, threshold: float):
        self.threshold = threshold
    
    def apply(self, person: Person) -> bool:
        return person.salary >= self.threshold


class AverageSalary(Filter[List[Person], float]):
    """Calculate average salary from list of persons."""
    def apply(self, people: List[Person]) -> float:
        if not people:
            return 0.0
        return sum(p.salary for p in people) / len(people)


def example_list_processing():
    print("\n" + "="*60)
    print("Example 3: List Processing")
    print("="*60)
    
    people = [
        Person("Alice", 30, "alice@example.com", 75000.0),
        Person("Bob", 17, "bob@example.com", 35000.0),
        Person("Charlie", 45, "charlie@example.com", 95000.0),
        Person("Diana", 28, "diana@example.com", 68000.0),
        Person("Eve", 16, "eve@example.com", 32000.0),
    ]
    
    print(f"Total people: {len(people)}")
    
    # Filter adults
    adults = FilterList(IsAdult()).apply(people)
    print(f"Adults (18+): {len(adults)}")
    print(f"Names: {[p.name for p in adults]}")
    
    # Filter high earners (>= $70k)
    high_earners = FilterList(HighEarner(70000)).apply(people)
    print(f"\nHigh earners (>=$70k): {len(high_earners)}")
    print(f"Names: {[p.name for p in high_earners]}")
    
    # Filter adults with high salary
    adult_high_earners = FilterList(
        AndFilter(IsAdult(), HighEarner(70000))
    ).apply(people)
    print(f"\nAdult high earners: {len(adult_high_earners)}")
    print(f"Names: {[p.name for p in adult_high_earners]}")
    
    # Calculate average salary of adults
    avg_salary = AverageSalary().apply(adults)
    print(f"\nAverage salary of adults: ${avg_salary:,.2f}")


# ============================================
# Example 4: String Processing
# ============================================

class Trim(Filter[str, str]):
    """Remove leading/trailing whitespace."""
    def apply(self, value: str) -> str:
        return value.strip()


class Replace(Filter[str, str]):
    """Replace substring."""
    def __init__(self, old: str, new: str):
        self.old = old
        self.new = new
    
    def apply(self, value: str) -> str:
        return value.replace(self.old, self.new)


class Truncate(Filter[str, str]):
    """Truncate string to max length."""
    def __init__(self, max_length: int, suffix: str = "..."):
        self.max_length = max_length
        self.suffix = suffix
    
    def apply(self, value: str) -> str:
        if len(value) <= self.max_length:
            return value
        return value[:self.max_length - len(self.suffix)] + self.suffix


class Slugify(Filter[str, str]):
    """Convert string to URL-friendly slug."""
    def apply(self, value: str) -> str:
        # Simple slugify: lowercase, replace spaces with dashes
        return value.lower().replace(" ", "-").replace("_", "-")


def example_string_processing():
    print("\n" + "="*60)
    print("Example 4: String Processing")
    print("="*60)
    
    # Clean and format a title
    raw_title = "  Hello World: A Programming Guide  "
    clean_title = fstr(raw_title) | Trim() | ToUpper()
    print(f"Raw: '{raw_title}'")
    print(f"Clean: '{clean_title}'")
    
    # Create a slug
    title = "My Awesome Blog Post"
    slug = fstr(title) | Slugify()
    print(f"\nTitle: '{title}'")
    print(f"Slug: '{slug}'")
    
    # Truncate long text
    long_text = "This is a very long piece of text that needs to be truncated"
    truncated = fstr(long_text) | Truncate(30)
    print(f"\nOriginal: '{long_text}'")
    print(f"Truncated: '{truncated}'")
    
    # Complex pipeline
    messy_input = "  Hello___World: This is a TEST  "
    result = fstr(messy_input) | Trim() | Replace("___", " ") | ToLower() | Slugify()
    print(f"\nMessy input: '{messy_input}'")
    print(f"Processed: '{result}'")


# ============================================
# Example 5: Mathematical Operations
# ============================================

class Square(Filter[float, float]):
    """Square a number."""
    def apply(self, value: float) -> float:
        return value ** 2


class SquareRoot(Filter[float, float]):
    """Calculate square root."""
    def apply(self, value: float) -> float:
        return value ** 0.5


class Abs(Filter[float, float]):
    """Absolute value."""
    def apply(self, value: float) -> float:
        return abs(value)


class Round(Filter[float, float]):
    """Round to n decimal places."""
    def __init__(self, decimals: int = 0):
        self.decimals = decimals
    
    def apply(self, value: float) -> float:
        return round(value, self.decimals)


class Clamp(Filter[float, float]):
    """Clamp value between min and max."""
    def __init__(self, min_val: float, max_val: float):
        self.min_val = min_val
        self.max_val = max_val
    
    def apply(self, value: float) -> float:
        return max(self.min_val, min(self.max_val, value))


def example_math_operations():
    print("\n" + "="*60)
    print("Example 5: Mathematical Operations")
    print("="*60)
    
    # Pythagorean theorem using composition
    a, b = 3.0, 4.0
    c_squared = fint(a) | Square() | Add(ffloat(b) | Square())
    c = c_squared | SquareRoot() | Round(2)
    print(f"Pythagorean: a={a}, b={b}, c={c}")
    
    # Clamp values
    value = 150.0
    clamped = ffloat(value) | Clamp(0.0, 100.0)
    print(f"\nValue {value} clamped to [0, 100]: {clamped}")
    
    # Complex calculation
    result = fint(5) | Mult(3) | Add(10) | Sub(2) | Div(2) | Square() | Round(2)
    print(f"\nComplex: (((5 * 3 + 10 - 2) / 2) ^ 2) = {result}")


# ============================================
# Example 6: Conditional Processing
# ============================================

class If(Filter[Any, Any]):
    """Conditional filter - apply one filter if condition is true, another if false."""
    def __init__(self, condition: Filter[Any, bool], 
                 then_filter: Filter, 
                 else_filter: Filter = None):
        self.condition = condition
        self.then_filter = then_filter
        self.else_filter = else_filter or Identity()
    
    def apply(self, value: Any) -> Any:
        if self.condition.apply(value):
            return self.then_filter.apply(value)
        else:
            return self.else_filter.apply(value)


class Identity(Filter[Any, Any]):
    """Identity filter - returns input unchanged."""
    def apply(self, value: Any) -> Any:
        return value


def example_conditional():
    print("\n" + "="*60)
    print("Example 6: Conditional Processing")
    print("="*60)
    
    # Apply bonus only if salary is below threshold
    person1 = Person("Alice", 30, "alice@example.com", 45000.0)
    person2 = Person("Bob", 35, "bob@example.com", 85000.0)
    
    class LowSalary(Filter[Person, bool]):
        def apply(self, person: Person) -> bool:
            return person.salary < 60000
    
    # Apply 20% bonus if salary < 60k, otherwise 5%
    conditional_bonus = If(
        LowSalary(),
        ApplyBonus(20),
        ApplyBonus(5)
    )
    
    result1 = person1 | conditional_bonus
    result2 = person2 | conditional_bonus
    
    print(f"{person1.name}: ${person1.salary:,.2f} -> ${result1.salary:,.2f}")
    print(f"{person2.name}: ${person2.salary:,.2f} -> ${result2.salary:,.2f}")


# ============================================
# Run All Examples
# ============================================

def main():
    print("\n" + "="*60)
    print("FUNCTIONAL PROGRAMMING FRAMEWORK - ADVANCED EXAMPLES")
    print("="*60)
    
    example_validation()
    example_transformation()
    example_list_processing()
    example_string_processing()
    example_math_operations()
    example_conditional()
    
    print("\n" + "="*60)
    print("All examples completed!")
    print("="*60 + "\n")


if __name__ == "__main__":
    main()
