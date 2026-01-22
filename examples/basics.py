"""
Main demo file for the Punctional framework.
This file now imports from the punctional package.
"""

from dataclasses import dataclass
from punctional import (
    Filter, Functional, fint, fstr, ffloat,
    Add, Mult, Sub, Div, AndFilter, OrFilter, NotFilter,
    GreaterThan, LessThan, Equals, ToUpper, ToLower, Contains,
    Map, FilterList, Compose
)


def basics():
    print("=" * 50)
    print("Functional Programming Framework Demo")
    print("=" * 50)
    
    # Example 1: Arithmetic operations
    print("\n1. Arithmetic Filters:")
    result = fint(10) | Add(5) | Mult(2) | Sub(3)
    print(f"   10 | Add(5) | Mult(2) | Sub(3) = {result}")
    
    # Example 2: Logical operations
    print("\n2. Logical Filters:")
    is_valid = fint(42) | AndFilter(GreaterThan(10), LessThan(100))
    print(f"   42 is between 10 and 100: {is_valid}")
    
    # Example 3: String operations
    print("\n3. String Filters:")
    text = fstr("hello world") | ToUpper() | Add("!")
    print(f"   'hello world' | ToUpper() | Add('!') = {text}")
    
    # Example 4: Filter composition
    print("\n4. Composed Filters:")
    double_plus_ten = Compose(Mult(2), Add(10))
    result = fint(5) | double_plus_ten
    print(f"   5 | (Mult(2) then Add(10)) = {result}")
    
    # Example 5: List operations
    print("\n5. List Filters:")
    numbers = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]
    
    # Create a custom filter for even numbers
    class IsEven(Filter[int, bool]):
        def apply(self, value: int) -> bool:
            return value % 2 == 0
    
    filtered = FilterList(IsEven()).apply(numbers)
    print(f"   Even numbers from {numbers[:5]}...: {filtered}")
    
    doubled = Map(Mult(2)).apply(filtered)
    print(f"   Doubled: {doubled}")
    
    # Example 6: Custom dataclass with Functional mixin
    print("\n6. Functional Dataclass:")
    
    @dataclass
    class Point(Functional):
        x: float
        y: float
        
        def __add__(self, other):
            return Point(self.x + other.x, self.y + other.y)
        
        def __mul__(self, scalar):
            return Point(self.x * scalar, self.y * scalar)
    
    point = Point(3, 4)
    
    # Create custom filter for Point
    class ScalePoint(Filter[Point, Point]):
        def __init__(self, factor):
            self.factor = factor
        
        def apply(self, point: Point) -> Point:
            return point * self.factor
    
    scaled = point | ScalePoint(2.5)
    print(f"   Point(3, 4) scaled by 2.5: Point({scaled.x}, {scaled.y})")
    
    print("\n" + "=" * 50)
    print("Framework ready! Try building your own filters!")
    print("=" * 50)


if __name__ == "__main__":
    basics()
