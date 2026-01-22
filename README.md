# Functional Programming Framework for Python

A powerful, composable functional programming framework for Python that brings filter-based transformations and method chaining to native types and custom dataclasses.

## 🚀 Features

- **Filter-based architecture**: Build composable transformations using the `Filter` base class
- **Method chaining**: Use the pipe operator (`|`) to chain operations elegantly
- **Native type support**: Enhanced `int`, `float`, and `str` types with functional capabilities
- **Dataclass integration**: Add functional superpowers to your custom dataclasses
- **Rich filter library**: Arithmetic, logical, comparison, and string operations out of the box
- **Type-safe**: Leverages Python's type system with generics

## 📦 Installation

Just copy `main.py` to your project - it has no external dependencies beyond Python's standard library!

## 🎯 Quick Start

```python
from main import fint, fstr, Add, Mult, Sub, ToUpper

# Arithmetic operations with method chaining
result = fint(10) | Add(5) | Mult(2) | Sub(3)
print(result)  # 27

# String operations
text = fstr("hello") | ToUpper() | Add(" WORLD!")
print(text)  # HELLO WORLD!
```

## 📚 Core Concepts

### 1. Filters

Filters are the building blocks of this framework. Every filter:
- Extends the `Filter[T, U]` base class
- Transforms input of type `T` to output of type `U`
- Implements the `apply(value)` method
- Can be called directly as `filter(value)` or via pipe: `value | filter`

```python
class Double(Filter[int, int]):
    def apply(self, value: int) -> int:
        return value * 2

result = fint(5) | Double()  # 10
```

### 2. Functional Types

Wrap native Python types to enable method chaining:

```python
from main import fint, ffloat, fstr

num = fint(42)      # Functional integer
dec = ffloat(3.14)  # Functional float
txt = fstr("hello") # Functional string
```

### 3. The Pipe Operator

Chain operations using the `|` operator:

```python
result = fint(10) | Add(5) | Mult(2) | Sub(3)
# Equivalent to: Sub(3).apply(Mult(2).apply(Add(5).apply(10)))
```

## 🔧 Built-in Filters

### Arithmetic Filters

```python
from main import Add, Sub, Mult, Div

result = fint(10) | Add(5)    # 15
result = fint(10) | Sub(3)    # 7
result = fint(10) | Mult(4)   # 40
result = fint(10) | Div(2)    # 5.0
```

### Logical Filters

```python
from main import AndFilter, OrFilter, NotFilter, GreaterThan, LessThan

# Check if value is between 10 and 100
is_valid = fint(42) | AndFilter(GreaterThan(10), LessThan(100))  # True

# Check if value is outside range
is_invalid = fint(5) | OrFilter(LessThan(10), GreaterThan(100))  # True

# Negate a condition
is_not_zero = fint(5) | NotFilter(Equals(0))  # True
```

### Comparison Filters

```python
from main import GreaterThan, LessThan, Equals

fint(42) | GreaterThan(10)  # True
fint(5) | LessThan(10)      # True
fint(42) | Equals(42)       # True
```

### String Filters

```python
from main import ToUpper, ToLower, Contains

fstr("hello") | ToUpper()          # "HELLO"
fstr("WORLD") | ToLower()          # "world"
fstr("hello world") | Contains("lo")  # True
```

### List Filters

```python
from main import Map, FilterList, Mult, GreaterThan

numbers = [1, 2, 3, 4, 5]

# Map a filter over a list
doubled = Map(Mult(2)).apply(numbers)  # [2, 4, 6, 8, 10]

# Filter a list
class IsEven(Filter[int, bool]):
    def apply(self, value: int) -> bool:
        return value % 2 == 0

evens = FilterList(IsEven()).apply(numbers)  # [2, 4]
```

## 🏗️ Building Custom Filters

### Simple Custom Filter

```python
from main import Filter

class Square(Filter[float, float]):
    """Square a number."""
    
    def apply(self, value: float) -> float:
        return value ** 2

result = fint(5) | Square()  # 25
```

### Parameterized Filter

```python
class Power(Filter[float, float]):
    """Raise to a power."""
    
    def __init__(self, exponent: float):
        self.exponent = exponent
    
    def apply(self, value: float) -> float:
        return value ** self.exponent

result = fint(2) | Power(3)  # 8
```

### Stateful Filter

```python
class RunningSum(Filter[int, int]):
    """Keep a running sum."""
    
    def __init__(self):
        self.total = 0
    
    def apply(self, value: int) -> int:
        self.total += value
        return self.total

summer = RunningSum()
print(summer(5))   # 5
print(summer(10))  # 15
print(summer(3))   # 18
```

## 🎨 Functional Dataclasses

Add functional capabilities to your custom dataclasses:

```python
from dataclasses import dataclass
from main import Functional, Filter

@dataclass
class Point(Functional):
    x: float
    y: float
    
    def __mul__(self, scalar):
        return Point(self.x * scalar, self.y * scalar)

# Create a custom filter for Point
class ScalePoint(Filter[Point, Point]):
    def __init__(self, factor: float):
        self.factor = factor
    
    def apply(self, point: Point) -> Point:
        return point * self.factor

# Use it!
point = Point(3, 4)
scaled = point | ScalePoint(2.5)
print(scaled)  # Point(x=7.5, y=10.0)
```

## 🔗 Filter Composition

### Using Compose

```python
from main import Compose, Mult, Add

# Create a reusable composed filter
double_plus_ten = Compose(Mult(2), Add(10))

result = fint(5) | double_plus_ten  # 20
```

### Using the Pipe Operator

```python
# Compose inline with |
transform = Mult(2) | Add(10) | Mult(3)
result = fint(5) | transform  # 60
```

## 🧪 Advanced Examples

### Complex Data Processing Pipeline

```python
from main import *

# Process a list of numbers
numbers = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]

# Filter even numbers, double them, and sum
class IsEven(Filter[int, bool]):
    def apply(self, value: int) -> bool:
        return value % 2 == 0

class Sum(Filter[list, int]):
    def apply(self, values: list) -> int:
        return sum(values)

result = (
    FilterList(IsEven())
    | Map(Mult(2))
    | Sum()
).apply(numbers)

print(result)  # 60 (2+4+6+8+10 = 30, doubled = 60)
```

### Custom Validation Filter

```python
@dataclass
class User(Functional):
    name: str
    age: int
    email: str

class ValidateUser(Filter[User, bool]):
    def apply(self, user: User) -> bool:
        return (
            len(user.name) > 0 and
            18 <= user.age <= 120 and
            "@" in user.email
        )

user = User("Alice", 25, "alice@example.com")
is_valid = user | ValidateUser()  # True
```

## 🎓 Design Principles

1. **Immutability**: Filters don't modify input; they return new values
2. **Composability**: Filters can be combined to create complex transformations
3. **Type Safety**: Generic types help catch errors at development time
4. **Readability**: Pipe operator makes data flow explicit and easy to follow

## 🤝 Contributing

This is a learning project! Feel free to:
- Add new filters
- Enhance existing ones
- Improve type annotations
- Add more examples

## 📝 License

MIT License - feel free to use this in your projects!

## 🌟 Next Steps

Try building:
- JSON transformation filters
- Async filters for I/O operations
- Caching/memoization filters
- Validation and error handling filters
- Integration with itertools and functools

Happy functional programming! 🎉