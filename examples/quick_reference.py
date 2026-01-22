"""
QUICK REFERENCE GUIDE
Punctional - Functional Programming Framework for Python

This is a cheat sheet for quick lookup of available filters and usage patterns.
"""

# ============================================
# BASIC USAGE
# ============================================

from punctional import fint, fstr, ffloat, Add, Mult

# Wrap native types to enable piping
x = fint(10)
s = fstr("hello")
f = ffloat(3.14)

# Use pipe operator to chain operations
result = fint(5) | Add(3) | Mult(2)  # (5 + 3) * 2 = 16


# ============================================
# ARITHMETIC FILTERS
# ============================================

"""
Add(value)          - Add a value
Sub(value)          - Subtract a value
Mult(value)         - Multiply by a value
Div(value)          - Divide by a value

Example:
    fint(10) | Add(5) | Mult(2) | Sub(3) | Div(4)  # 5.5
"""


# ============================================
# COMPARISON FILTERS
# ============================================

"""
GreaterThan(value)  - Check if > value
LessThan(value)     - Check if < value
Equals(value)       - Check if == value

Example:
    fint(42) | GreaterThan(10)  # True
    fint(5) | LessThan(10)      # True
    fint(42) | Equals(42)       # True
"""


# ============================================
# LOGICAL FILTERS
# ============================================

"""
AndFilter(*filters)  - Logical AND (all must be True)
OrFilter(*filters)   - Logical OR (any must be True)
NotFilter(filter)    - Logical NOT (negate result)

Example:
    fint(42) | AndFilter(GreaterThan(10), LessThan(100))  # True
    fint(5) | OrFilter(LessThan(10), GreaterThan(100))    # True
    fint(5) | NotFilter(Equals(0))                        # True
"""


# ============================================
# STRING FILTERS
# ============================================

"""
ToUpper()           - Convert to uppercase
ToLower()           - Convert to lowercase
Contains(substring) - Check if contains substring
Add(string)         - Concatenate string
Mult(n)             - Repeat string n times

Example:
    fstr("hello") | ToUpper() | Add("!")        # "HELLO!"
    fstr("world") | ToLower()                   # "world"
    fstr("hello world") | Contains("world")     # True
    fstr("ha") | Mult(3)                        # "hahaha"
"""


# ============================================
# LIST FILTERS
# ============================================

"""
Map(filter)              - Apply filter to each element
FilterList(predicate)    - Filter list by predicate
Reduce(filter, initial)  - Reduce list to single value

Example:
    numbers = [1, 2, 3, 4, 5]
    Map(Mult(2)).apply(numbers)              # [2, 4, 6, 8, 10]
    FilterList(GreaterThan(2)).apply(numbers) # [3, 4, 5]
"""


# ============================================
# COMPOSITION
# ============================================

"""
Compose(*filters)  - Compose multiple filters into pipeline
filter1 | filter2  - Pipe operator (alternative syntax)

Example:
    # Create reusable composed filter
    double_plus_ten = Compose(Mult(2), Add(10))
    fint(5) | double_plus_ten  # 20
    
    # Or use inline
    result = fint(5) | Mult(2) | Add(10)  # 20
"""


# ============================================
# CREATING CUSTOM FILTERS
# ============================================

"""
# Simple filter
class Square(Filter[int, int]):
    def apply(self, value: int) -> int:
        return value ** 2

# Parameterized filter
class Power(Filter[int, int]):
    def __init__(self, exponent: int):
        self.exponent = exponent
    
    def apply(self, value: int) -> int:
        return value ** self.exponent

# Usage
fint(5) | Square()      # 25
fint(2) | Power(3)      # 8
"""


# ============================================
# FUNCTIONAL DATACLASSES
# ============================================

"""
from dataclasses import dataclass
from punctional import Functional, Filter

@dataclass
class Point(Functional):
    x: float
    y: float
    
    def __mul__(self, scalar):
        return Point(self.x * scalar, self.y * scalar)

class ScalePoint(Filter[Point, Point]):
    def __init__(self, factor: float):
        self.factor = factor
    
    def apply(self, point: Point) -> Point:
        return point * self.factor

# Usage
point = Point(3, 4)
scaled = point | ScalePoint(2)  # Point(6, 8)
"""


# ============================================
# COMMON PATTERNS
# ============================================

"""
# 1. Validation Pipeline
user | AndFilter(
    ValidateName(),
    ValidateEmail(),
    ValidateAge()
)

# 2. Data Transformation Pipeline
person | ApplyBonus(10) | PromoteAge() | SaveToDatabase()

# 3. List Processing Pipeline
numbers | FilterList(IsEven()) | Map(Mult(2)) | Sum()

# 4. String Cleaning Pipeline
text | Trim() | ToLower() | Replace("_", "-") | Slugify()

# 5. Conditional Processing
value | If(
    GreaterThan(100),
    ApplyPremiumDiscount(),
    ApplyStandardDiscount()
)
"""


# ============================================
# TYPE CONVERSION IN CHAINS
# ============================================

"""
Results are automatically wrapped to continue chaining:
    
    fint(10) | Add(5)        # Returns FunctionalInt(15)
    fint(10) | Div(4)        # Returns FunctionalFloat(2.5)
    fstr("hi") | ToUpper()   # Returns FunctionalStr("HI")

This allows unlimited chaining:
    
    fint(5) | Add(5) | Mult(2) | Sub(3) | Div(7)  # Works!
"""


# ============================================
# BEST PRACTICES
# ============================================

"""
1. Keep filters PURE (no side effects when possible)
2. Make filters COMPOSABLE (single responsibility)
3. Use TYPE HINTS for better IDE support
4. Create DOMAIN-SPECIFIC filters for readability
5. Use DESCRIPTIVE NAMES for filters

Good:
    class ValidateEmail(Filter[str, bool]): ...
    class ApplyDiscount(Filter[Product, Product]): ...
    class FormatCurrency(Filter[float, str]): ...

Bad:
    class DoStuff(Filter[Any, Any]): ...
    class Process(Filter[Any, Any]): ...
"""


# ============================================
# DEBUGGING TIPS
# ============================================

"""
1. Break complex chains into steps:
    step1 = value | Filter1()
    step2 = step1 | Filter2()
    result = step2 | Filter3()

2. Create debug filter:
    class Debug(Filter[Any, Any]):
        def apply(self, value: Any) -> Any:
            print(f"Debug: {value}")
            return value
    
    result = fint(5) | Add(3) | Debug() | Mult(2)

3. Use explicit types for clarity:
    def process(value: FunctionalInt) -> FunctionalInt:
        return value | Add(5) | Mult(2)
"""


# ============================================
# PERFORMANCE NOTES
# ============================================

"""
1. Filter creation is lightweight - create them as needed
2. Composed filters are evaluated lazily (only when apply() is called)
3. Stateful filters maintain state across calls
4. For large lists, consider generators instead of Map/FilterList
5. Avoid deeply nested Compose - flat is better than nested
"""


# ============================================
# INTEGRATION WITH STANDARD LIBRARY
# ============================================

"""
Works well with:
- itertools: Use with Map and FilterList
- functools: Can wrap reduce, partial, etc.
- dataclasses: Add Functional mixin
- typing: Use generics for type safety
- datetime: Create date/time filters
- json: Create serialization filters
- pathlib: Create file path filters
"""


print(__doc__)
print("\nFor full examples, run:")
print("  - python main.py        (basic demo)")
print("  - python examples.py    (advanced examples)")
print("  - python extending.py   (extension guide)")
print("  - python tests.py       (unit tests)")
