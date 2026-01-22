"""Tests for custom filters and extensions."""

import pytest
from punctional import Filter, fint, fstr


class Square(Filter[int, int]):
    """Square a number."""
    def apply(self, value: int) -> int:
        return value ** 2


class Power(Filter[int, int]):
    """Raise to a power."""
    def __init__(self, exponent: int):
        self.exponent = exponent
    
    def apply(self, value: int) -> int:
        return value ** self.exponent


class Reverse(Filter[str, str]):
    """Reverse a string."""
    def apply(self, value: str) -> str:
        return value[::-1]


class TestCustomFilters:
    """Test suite for custom user-defined filters."""
    
    def test_simple_custom_filter(self):
        """Test a simple custom filter."""
        result = fint(5) | Square()
        assert result == 25
    
    def test_parameterized_custom_filter(self):
        """Test a parameterized custom filter."""
        result = fint(2) | Power(3)
        assert result == 8
        
        result = fint(5) | Power(2)
        assert result == 25
    
    def test_custom_string_filter(self):
        """Test a custom string filter."""
        result = fstr("hello") | Reverse()
        assert result == "olleh"
    
    def test_chaining_custom_filters(self):
        """Test chaining multiple custom filters."""
        result = fint(2) | Power(3) | Square()  # (2^3)^2 = 8^2 = 64
        assert result == 64
    
    def test_custom_filter_with_builtin(self):
        """Test mixing custom filters with built-in filters."""
        from punctional import Add, Mult
        result = fint(3) | Square() | Add(1) | Mult(2)  # ((3^2) + 1) * 2 = 20
        assert result == 20
    
    def test_custom_filter_callable(self):
        """Test that custom filters are callable."""
        square = Square()
        assert square(5) == 25
        assert square(10) == 100
