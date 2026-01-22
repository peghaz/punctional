"""Tests for logical filters."""

import pytest
from punctional import fint, AndFilter, OrFilter, NotFilter, GreaterThan, LessThan, Equals


class TestLogicalFilters:
    """Test suite for logical filters."""
    
    def test_and_filter_all_true(self):
        """Test AndFilter when all conditions are true."""
        result = fint(7) | AndFilter(GreaterThan(5), LessThan(10))
        assert result is True
    
    def test_and_filter_one_false(self):
        """Test AndFilter when one condition is false."""
        result = fint(3) | AndFilter(GreaterThan(5), LessThan(10))
        assert result is False
    
    def test_and_filter_all_false(self):
        """Test AndFilter when all conditions are false."""
        result = fint(15) | AndFilter(GreaterThan(20), LessThan(10))
        assert result is False
    
    def test_or_filter_one_true(self):
        """Test OrFilter when one condition is true."""
        result = fint(3) | OrFilter(LessThan(5), GreaterThan(10))
        assert result is True
    
    def test_or_filter_all_true(self):
        """Test OrFilter when all conditions are true."""
        result = fint(7) | OrFilter(GreaterThan(5), LessThan(10))
        assert result is True
    
    def test_or_filter_all_false(self):
        """Test OrFilter when all conditions are false."""
        result = fint(7) | OrFilter(LessThan(5), GreaterThan(10))
        assert result is False
    
    def test_not_filter_negation(self):
        """Test NotFilter negates the result."""
        result = fint(10) | NotFilter(Equals(5))
        assert result is True
        
        result = fint(10) | NotFilter(Equals(10))
        assert result is False
    
    def test_complex_logical_expression(self):
        """Test complex logical combinations."""
        # Value between 10 and 100, or greater than 200
        result = fint(42) | OrFilter(
            AndFilter(GreaterThan(10), LessThan(100)),
            GreaterThan(200)
        )
        assert result is True
        
        result = fint(250) | OrFilter(
            AndFilter(GreaterThan(10), LessThan(100)),
            GreaterThan(200)
        )
        assert result is True
        
        result = fint(150) | OrFilter(
            AndFilter(GreaterThan(10), LessThan(100)),
            GreaterThan(200)
        )
        assert result is False
