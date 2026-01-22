"""Tests for list filters."""

import pytest
from punctional import Filter, Map, FilterList, Mult, Add, GreaterThan


class IsEven(Filter[int, bool]):
    """Helper filter for testing."""
    def apply(self, value: int) -> bool:
        return value % 2 == 0


class TestListFilters:
    """Test suite for list filters."""
    
    def test_map_filter(self):
        """Test Map filter."""
        numbers = [1, 2, 3, 4, 5]
        doubled = Map(Mult(2)).apply(numbers)
        assert doubled == [2, 4, 6, 8, 10]
    
    def test_map_with_add(self):
        """Test Map with Add filter."""
        numbers = [1, 2, 3, 4, 5]
        incremented = Map(Add(10)).apply(numbers)
        assert incremented == [11, 12, 13, 14, 15]
    
    def test_map_empty_list(self):
        """Test Map on empty list."""
        empty = []
        result = Map(Mult(2)).apply(empty)
        assert result == []
    
    def test_filter_list_with_custom_predicate(self):
        """Test FilterList with custom predicate."""
        numbers = [1, 2, 3, 4, 5]
        evens = FilterList(IsEven()).apply(numbers)
        assert evens == [2, 4]
    
    def test_filter_list_with_comparison(self):
        """Test FilterList with comparison predicate."""
        numbers = [1, 2, 3, 4, 5]
        greater_than_three = FilterList(GreaterThan(3)).apply(numbers)
        assert greater_than_three == [4, 5]
    
    def test_filter_list_empty_result(self):
        """Test FilterList returning empty list."""
        numbers = [1, 2, 3]
        result = FilterList(GreaterThan(10)).apply(numbers)
        assert result == []
    
    def test_filter_list_all_match(self):
        """Test FilterList when all elements match."""
        numbers = [2, 4, 6, 8]
        result = FilterList(IsEven()).apply(numbers)
        assert result == [2, 4, 6, 8]
    
    def test_chained_map_and_filter(self):
        """Test chaining Map and FilterList."""
        numbers = [1, 2, 3, 4, 5]
        # Add 1 to each, then filter values > 3
        result = Map(Add(1)).apply(numbers)
        result = FilterList(GreaterThan(3)).apply(result)
        assert result == [4, 5, 6]
    
    def test_map_preserves_order(self):
        """Test that Map preserves list order."""
        numbers = [5, 3, 8, 1, 9]
        doubled = Map(Mult(2)).apply(numbers)
        assert doubled == [10, 6, 16, 2, 18]
    
    def test_filter_preserves_order(self):
        """Test that FilterList preserves order."""
        numbers = [5, 2, 8, 1, 9, 4]
        evens = FilterList(IsEven()).apply(numbers)
        assert evens == [2, 8, 4]
