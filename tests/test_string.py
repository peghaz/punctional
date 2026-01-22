"""Tests for string filters."""

import pytest
from punctional import fstr, ToUpper, ToLower, Contains, Add, Mult


class TestStringFilters:
    """Test suite for string filters."""
    
    def test_to_upper(self):
        """Test ToUpper filter."""
        result = fstr("hello") | ToUpper()
        assert result == "HELLO"
    
    def test_to_lower(self):
        """Test ToLower filter."""
        result = fstr("WORLD") | ToLower()
        assert result == "world"
    
    def test_contains_true(self):
        """Test Contains when substring is present."""
        result = fstr("hello world") | Contains("world")
        assert result is True
    
    def test_contains_false(self):
        """Test Contains when substring is not present."""
        result = fstr("hello world") | Contains("xyz")
        assert result is False
    
    def test_string_concatenation_with_add(self):
        """Test string concatenation using Add."""
        result = fstr("hello") | Add(" ") | Add("world")
        assert result == "hello world"
    
    def test_string_multiplication_with_mult(self):
        """Test string repetition using Mult."""
        result = fstr("ha") | Mult(3)
        assert result == "hahaha"
    
    def test_chained_string_operations(self):
        """Test chaining multiple string operations."""
        result = fstr("hello") | ToUpper() | Add(" WORLD") | Add("!")
        assert result == "HELLO WORLD!"
    
    def test_empty_string(self):
        """Test operations on empty string."""
        result = fstr("") | Add("hello")
        assert result == "hello"
        
        result = fstr("") | ToUpper()
        assert result == ""
    
    def test_case_operations_preserve_non_alpha(self):
        """Test that case operations preserve non-alphabetic characters."""
        result = fstr("hello123!") | ToUpper()
        assert result == "HELLO123!"
        
        result = fstr("WORLD456?") | ToLower()
        assert result == "world456?"
    
    def test_contains_is_case_sensitive(self):
        """Test that Contains is case-sensitive."""
        result = fstr("Hello World") | Contains("hello")
        assert result is False
        
        result = fstr("Hello World") | Contains("Hello")
        assert result is True
