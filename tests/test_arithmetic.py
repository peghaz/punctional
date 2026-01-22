"""Tests for arithmetic filters."""

import pytest
from punctional import fint, Add, Mult, Sub, Div


class TestArithmeticFilters:
    """Test suite for arithmetic filters."""
    
    def test_add_filter(self):
        """Test Add filter."""
        result = fint(10) | Add(5)
        assert result == 15
    
    def test_mult_filter(self):
        """Test Mult filter."""
        result = fint(10) | Mult(3)
        assert result == 30
    
    def test_sub_filter(self):
        """Test Sub filter."""
        result = fint(10) | Sub(3)
        assert result == 7
    
    def test_div_filter(self):
        """Test Div filter."""
        result = fint(10) | Div(2)
        assert result == 5.0
    
    def test_chained_arithmetic(self):
        """Test chaining multiple arithmetic operations."""
        result = fint(5) | Add(5) | Mult(2) | Sub(3)
        assert result == 17
    
    def test_add_with_floats(self):
        """Test Add with floating point numbers."""
        result = fint(10) | Add(2.5)
        assert result == 12.5
    
    def test_mult_with_zero(self):
        """Test multiplication by zero."""
        result = fint(42) | Mult(0)
        assert result == 0
    
    def test_div_result_is_float(self):
        """Test that division returns a float."""
        result = fint(10) | Div(4)
        assert isinstance(result, float)
        assert result == 2.5
    
    def test_negative_numbers(self):
        """Test arithmetic with negative numbers."""
        result = fint(-5) | Mult(2) | Add(10)
        assert result == 0
    
    def test_complex_chain(self):
        """Test a complex arithmetic chain."""
        result = fint(100) | Div(4) | Add(10) | Mult(2) | Sub(5)
        assert result == 65.0
