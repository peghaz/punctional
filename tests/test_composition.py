"""Tests for composition."""

import pytest
from punctional import fint, Compose, Add, Mult, Sub, Div


class TestComposition:
    """Test suite for filter composition."""
    
    def test_compose_two_filters(self):
        """Test composing two filters."""
        double_plus_five = Compose(Mult(2), Add(5))
        result = fint(10) | double_plus_five
        assert result == 25
    
    def test_compose_multiple_filters(self):
        """Test composing multiple filters."""
        complex_filter = Compose(
            Mult(2),
            Add(10),
            Sub(5),
            Div(3)
        )
        result = fint(10) | complex_filter
        assert result == 25 / 3
    
    def test_compose_single_filter(self):
        """Test compose with a single filter."""
        single = Compose(Mult(2))
        result = fint(5) | single
        assert result == 10
    
    def test_compose_empty(self):
        """Test compose with no filters."""
        empty = Compose()
        result = fint(42) | empty
        assert result == 42
    
    def test_compose_order_matters(self):
        """Test that the order of composition matters."""
        add_then_mult = Compose(Add(5), Mult(2))
        mult_then_add = Compose(Mult(2), Add(5))
        
        result1 = fint(10) | add_then_mult  # (10 + 5) * 2 = 30
        result2 = fint(10) | mult_then_add  # (10 * 2) + 5 = 25
        
        assert result1 == 30
        assert result2 == 25
        assert result1 != result2
    
    def test_compose_reusability(self):
        """Test that composed filters are reusable."""
        transform = Compose(Mult(2), Add(10))
        
        result1 = fint(5) | transform
        result2 = fint(10) | transform
        
        assert result1 == 20
        assert result2 == 30
    
    def test_nested_compose(self):
        """Test composing composed filters."""
        inner = Compose(Mult(2), Add(5))
        outer = Compose(inner, Mult(3))
        
        result = fint(10) | outer  # ((10 * 2) + 5) * 3 = 75
        assert result == 75
