"""Tests for functional types."""

import pytest
from punctional import fint, ffloat, fstr, FunctionalInt, FunctionalFloat, FunctionalStr, Add, Mult


class TestFunctionalTypes:
    """Test suite for functional wrapper types."""
    
    def test_fint_type(self):
        """Test that fint creates FunctionalInt."""
        num = fint(5)
        assert isinstance(num, FunctionalInt)
        assert isinstance(num, int)
        assert num == 5
    
    def test_ffloat_type(self):
        """Test that ffloat creates FunctionalFloat."""
        num = ffloat(3.14)
        assert isinstance(num, FunctionalFloat)
        assert isinstance(num, float)
        assert num == 3.14
    
    def test_fstr_type(self):
        """Test that fstr creates FunctionalStr."""
        text = fstr("hello")
        assert isinstance(text, FunctionalStr)
        assert isinstance(text, str)
        assert text == "hello"
    
    def test_fint_piping(self):
        """Test piping with FunctionalInt."""
        result = fint(5) | Add(3)
        assert result == 8
        assert isinstance(result, FunctionalInt)
    
    def test_ffloat_piping(self):
        """Test piping with FunctionalFloat."""
        result = ffloat(3.14) | Mult(2)
        assert result == 6.28
        assert isinstance(result, FunctionalFloat)
    
    def test_fstr_piping(self):
        """Test piping with FunctionalStr."""
        from punctional import ToUpper
        result = fstr("hello") | ToUpper()
        assert result == "HELLO"
        assert isinstance(result, FunctionalStr)
    
    def test_chained_operations_return_functional_types(self):
        """Test that chained operations continue to return functional types."""
        result = fint(5) | Add(3) | Mult(2)
        assert result == 16
        assert isinstance(result, (FunctionalInt, FunctionalFloat))
    
    def test_fint_behaves_as_int(self):
        """Test that FunctionalInt can be used as regular int."""
        num = fint(5)
        assert num + 3 == 8
        assert num * 2 == 10
        assert num - 1 == 4
    
    def test_ffloat_behaves_as_float(self):
        """Test that FunctionalFloat can be used as regular float."""
        num = ffloat(5.5)
        assert num + 2.5 == 8.0
        assert num * 2 == 11.0
    
    def test_fstr_behaves_as_str(self):
        """Test that FunctionalStr can be used as regular str."""
        text = fstr("hello")
        assert text + " world" == "hello world"
        assert text.upper() == "HELLO"
        assert len(text) == 5
    
    def test_type_conversion_in_chain(self):
        """Test that type conversion works in chains."""
        from punctional import Div
        # Division converts int to float
        result = fint(10) | Div(4)
        assert result == 2.5
        assert isinstance(result, float)
    
    def test_fint_bitwise_or_with_int(self):
        """Test that bitwise OR still works for FunctionalInt."""
        num = fint(5)
        # Bitwise OR with another int should work
        result = num | 3  # 5 | 3 = 7 in bitwise
        assert result == 7
