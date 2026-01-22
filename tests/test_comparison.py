"""Tests for comparison filters."""

import pytest
from punctional import fint, GreaterThan, LessThan, Equals


class TestComparisonFilters:
    """Test suite for comparison filters."""
    
    def test_greater_than_true(self):
        """Test GreaterThan when condition is true."""
        result = fint(10) | GreaterThan(5)
        assert result is True
    
    def test_greater_than_false(self):
        """Test GreaterThan when condition is false."""
        result = fint(3) | GreaterThan(5)
        assert result is False
    
    def test_greater_than_equal(self):
        """Test GreaterThan with equal values."""
        result = fint(5) | GreaterThan(5)
        assert result is False
    
    def test_less_than_true(self):
        """Test LessThan when condition is true."""
        result = fint(3) | LessThan(5)
        assert result is True
    
    def test_less_than_false(self):
        """Test LessThan when condition is false."""
        result = fint(10) | LessThan(5)
        assert result is False
    
    def test_less_than_equal(self):
        """Test LessThan with equal values."""
        result = fint(5) | LessThan(5)
        assert result is False
    
    def test_equals_true(self):
        """Test Equals when values match."""
        result = fint(5) | Equals(5)
        assert result is True
    
    def test_equals_false(self):
        """Test Equals when values don't match."""
        result = fint(5) | Equals(10)
        assert result is False
    
    def test_comparison_with_floats(self):
        """Test comparisons with floating point numbers."""
        result = fint(10) | GreaterThan(9.5)
        assert result is True
        
        result = fint(10) | LessThan(10.5)
        assert result is True
    
    def test_comparison_with_negatives(self):
        """Test comparisons with negative numbers."""
        result = fint(-5) | GreaterThan(-10)
        assert result is True
        
        result = fint(-5) | LessThan(-3)
        assert result is True
