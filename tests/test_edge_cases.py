"""Tests for edge cases and special scenarios."""

import pytest
from punctional import fint, fstr, ffloat, Add, Mult, Div, Sub


class TestEdgeCases:
    """Test suite for edge cases and boundary conditions."""
    
    def test_add_to_zero(self):
        """Test adding to zero."""
        result = fint(0) | Add(5)
        assert result == 5
    
    def test_multiply_by_zero(self):
        """Test multiplying by zero."""
        result = fint(42) | Mult(0)
        assert result == 0
    
    def test_multiply_negative(self):
        """Test multiplying negative numbers."""
        result = fint(-5) | Mult(2)
        assert result == -10
    
    def test_add_negative(self):
        """Test adding negative numbers."""
        result = fint(10) | Add(-3)
        assert result == 7
    
    def test_division_by_one(self):
        """Test division by one."""
        result = fint(42) | Div(1)
        assert result == 42.0
    
    def test_division_resulting_in_float(self):
        """Test division that results in float."""
        result = fint(10) | Div(4)
        assert result == 2.5
        assert isinstance(result, float)
    
    def test_empty_string_operations(self):
        """Test operations on empty string."""
        result = fstr("") | Add("hello")
        assert result == "hello"
        
        from punctional import ToUpper
        result = fstr("") | ToUpper()
        assert result == ""
    
    def test_string_mult_by_zero(self):
        """Test string multiplication by zero."""
        result = fstr("hello") | Mult(0)
        assert result == ""
    
    def test_string_mult_by_one(self):
        """Test string multiplication by one."""
        result = fstr("hello") | Mult(1)
        assert result == "hello"
    
    def test_type_conversion_chain(self):
        """Test type conversion through chain."""
        # Start with int, convert to float via division
        result = fint(5) | Mult(2) | Div(2)
        assert result == 5.0
        assert isinstance(result, float)
    
    def test_very_large_numbers(self):
        """Test with very large numbers."""
        result = fint(10**10) | Mult(2)
        assert result == 2 * (10**10)
    
    def test_very_small_numbers(self):
        """Test with very small floats."""
        result = ffloat(0.0001) | Mult(10)
        assert abs(result - 0.001) < 1e-10
    
    def test_multiple_zeros_in_chain(self):
        """Test chain with multiple zero operations."""
        result = fint(5) | Add(0) | Mult(1) | Sub(0)
        assert result == 5
    
    def test_special_string_characters(self):
        """Test strings with special characters."""
        from punctional import ToUpper
        result = fstr("hello@world!") | ToUpper()
        assert result == "HELLO@WORLD!"
        
        result = fstr("line1\nline2") | Add("\nline3")
        assert result == "line1\nline2\nline3"
    
    def test_unicode_strings(self):
        """Test operations on Unicode strings."""
        from punctional import ToUpper
        result = fstr("héllo") | ToUpper()
        assert result == "HÉLLO"
        
        result = fstr("你好") | Add("世界")
        assert result == "你好世界"
