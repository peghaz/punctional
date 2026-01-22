"""Tests for dataclass integration with Functional mixin."""

import pytest
from dataclasses import dataclass
from punctional import Functional, Filter


@dataclass
class Point(Functional):
    """A 2D point."""
    x: float
    y: float
    
    def __mul__(self, scalar):
        return Point(self.x * scalar, self.y * scalar)
    
    def __add__(self, other):
        return Point(self.x + other.x, self.y + other.y)


class ScalePoint(Filter[Point, Point]):
    """Scale a point by a factor."""
    def __init__(self, factor: float):
        self.factor = factor
    
    def apply(self, point: Point) -> Point:
        return point * self.factor


class TranslatePoint(Filter[Point, Point]):
    """Translate a point by an offset."""
    def __init__(self, dx: float, dy: float):
        self.dx = dx
        self.dy = dy
    
    def apply(self, point: Point) -> Point:
        return Point(point.x + self.dx, point.y + self.dy)


class DistanceFromOrigin(Filter[Point, float]):
    """Calculate distance from origin."""
    def apply(self, point: Point) -> float:
        return (point.x ** 2 + point.y ** 2) ** 0.5


class TestDataclassIntegration:
    """Test suite for Functional mixin with dataclasses."""
    
    def test_dataclass_with_functional_mixin(self):
        """Test that dataclass can use Functional mixin."""
        point = Point(3, 4)
        assert isinstance(point, Functional)
        assert point.x == 3
        assert point.y == 4
    
    def test_pipe_with_dataclass(self):
        """Test piping with dataclass."""
        point = Point(3, 4)
        scaled = point | ScalePoint(2)
        
        assert scaled.x == 6
        assert scaled.y == 8
    
    def test_chained_dataclass_operations(self):
        """Test chaining operations on dataclass."""
        point = Point(3, 4)
        result = point | ScalePoint(2) | TranslatePoint(1, 1)
        
        assert result.x == 7  # 3 * 2 + 1
        assert result.y == 9  # 4 * 2 + 1
    
    def test_dataclass_to_primitive_type(self):
        """Test filter that converts dataclass to primitive type."""
        point = Point(3, 4)
        distance = point | DistanceFromOrigin()
        
        assert distance == 5.0
        assert isinstance(distance, float)
    
    def test_dataclass_filter_reusability(self):
        """Test that filters work with different dataclass instances."""
        scale = ScalePoint(3)
        
        p1 = Point(1, 2) | scale
        p2 = Point(4, 5) | scale
        
        assert p1.x == 3 and p1.y == 6
        assert p2.x == 12 and p2.y == 15
    
    def test_dataclass_operations_preserve_type(self):
        """Test that operations preserve the dataclass type."""
        point = Point(2, 3)
        scaled = point | ScalePoint(2)
        
        assert isinstance(scaled, Point)
        assert hasattr(scaled, 'x')
        assert hasattr(scaled, 'y')
