"""
Tests for monad implementations (Option and Result).
"""

import pytest
from punctional import (
    Option, Some, Nothing, some,
    Result, Ok, Error, try_result
)


class TestOption:
    """Tests for Option monad."""

    def test_some_creation(self):
        """Test creating Some with a value."""
        opt = Some(42)
        assert opt.is_some()
        assert not opt.is_nothing()
        assert opt.get_or_else(0) == 42
        assert opt.get_or_none() == 42

    def test_nothing_creation(self):
        """Test creating Nothing."""
        opt = Nothing()
        assert opt.is_nothing()
        assert not opt.is_some()
        assert opt.get_or_else(99) == 99
        assert opt.get_or_none() is None

    def test_nothing_singleton(self):
        """Test that Nothing is a singleton."""
        n1 = Nothing()
        n2 = Nothing()
        assert n1 is n2

    def test_some_map(self):
        """Test mapping over Some."""
        opt = Some(5)
        result = opt.map(lambda x: x * 2)
        assert result.is_some()
        assert result.get_or_else(0) == 10

    def test_nothing_map(self):
        """Test mapping over Nothing."""
        opt = Nothing()
        result = opt.map(lambda x: x * 2)
        assert result.is_nothing()

    def test_some_flat_map(self):
        """Test flat_map with Some returning Some."""
        opt = Some(5)
        result = opt.flat_map(lambda x: Some(x * 2))
        assert result.is_some()
        assert result.get_or_else(0) == 10

    def test_some_flat_map_to_nothing(self):
        """Test flat_map with Some returning Nothing."""
        opt = Some(5)
        result = opt.flat_map(lambda x: Nothing())
        assert result.is_nothing()

    def test_nothing_flat_map(self):
        """Test flat_map on Nothing."""
        opt = Nothing()
        result = opt.flat_map(lambda x: Some(x * 2))
        assert result.is_nothing()

    def test_some_bind(self):
        """Test bind (alias for flat_map)."""
        opt = Some(10)
        result = opt.bind(lambda x: Some(x + 5))
        assert result.get_or_else(0) == 15

    def test_some_filter_passes(self):
        """Test filter when predicate passes."""
        opt = Some(10)
        result = opt.filter(lambda x: x > 5)
        assert result.is_some()
        assert result.get_or_else(0) == 10

    def test_some_filter_fails(self):
        """Test filter when predicate fails."""
        opt = Some(3)
        result = opt.filter(lambda x: x > 5)
        assert result.is_nothing()

    def test_nothing_filter(self):
        """Test filter on Nothing."""
        opt = Nothing()
        result = opt.filter(lambda x: x > 5)
        assert result.is_nothing()

    def test_some_or_else(self):
        """Test or_else with Some."""
        opt = Some(5)
        result = opt.or_else(Some(10))
        assert result.get_or_else(0) == 5

    def test_nothing_or_else(self):
        """Test or_else with Nothing."""
        opt = Nothing()
        result = opt.or_else(Some(10))
        assert result.get_or_else(0) == 10

    def test_some_truthiness(self):
        """Test that Some is truthy."""
        opt = Some(42)
        assert bool(opt) is True
        assert opt

    def test_nothing_truthiness(self):
        """Test that Nothing is falsy."""
        opt = Nothing()
        assert bool(opt) is False
        assert not opt

    def test_chained_operations(self):
        """Test chaining multiple operations."""
        result = (Some(5)
                  .map(lambda x: x * 2)
                  .map(lambda x: x + 3)
                  .filter(lambda x: x > 10))
        assert result.get_or_else(0) == 13

    def test_chained_operations_with_nothing(self):
        """Test chaining that results in Nothing."""
        result = (Some(5)
                  .map(lambda x: x * 2)
                  .filter(lambda x: x > 100)
                  .map(lambda x: x + 3))
        assert result.is_nothing()


class TestSomeGenerator:
    """Tests for some() generator function."""

    def test_some_with_value(self):
        """Test some() with a non-None value."""
        result = some(42)
        assert result.is_some()
        assert result.get_or_else(0) == 42

    def test_some_with_none_default(self):
        """Test some() with None (default behavior)."""
        result = some(None)
        assert result.is_nothing()

    def test_some_with_none_allow_none(self):
        """Test some() with None and allow_none=True."""
        result = some(None, allow_none=True)
        assert result.is_some()
        assert result.get_or_none() is None

    def test_some_with_zero(self):
        """Test some() with zero value."""
        result = some(0)
        assert result.is_some()
        assert result.get_or_else(-1) == 0

    def test_some_with_empty_string(self):
        """Test some() with empty string."""
        result = some("")
        assert result.is_some()
        assert result.get_or_else("default") == ""

    def test_some_with_false(self):
        """Test some() with False boolean."""
        result = some(False)
        assert result.is_some()
        assert result.get_or_else(True) is False

    def test_some_chaining(self):
        """Test chaining operations from some()."""
        result = some(5).map(lambda x: x * 2).filter(lambda x: x > 5)
        assert result.get_or_else(0) == 10


class TestResult:
    """Tests for Result monad."""

    def test_ok_creation(self):
        """Test creating Ok result."""
        result = Ok(42)
        assert result.is_ok()
        assert not result.is_error()
        assert result.get_or_else(0) == 42

    def test_error_creation(self):
        """Test creating Error result."""
        result = Error("Something went wrong")
        assert result.is_error()
        assert not result.is_ok()
        assert result.get_or_else(99) == 99

    def test_ok_map(self):
        """Test mapping over Ok."""
        result = Ok(5)
        mapped = result.map(lambda x: x * 2)
        assert mapped.is_ok()
        assert mapped.get_or_else(0) == 10

    def test_error_map(self):
        """Test mapping over Error."""
        result = Error("fail")
        mapped = result.map(lambda x: x * 2)
        assert mapped.is_error()

    def test_ok_map_error(self):
        """Test map_error on Ok."""
        result = Ok(5)
        mapped = result.map_error(lambda e: f"Error: {e}")
        assert mapped.is_ok()
        assert mapped.get_or_else(0) == 5

    def test_error_map_error(self):
        """Test map_error on Error."""
        result = Error("fail")
        mapped = result.map_error(lambda e: f"Error: {e}")
        assert mapped.is_error()
        assert mapped.error == "Error: fail"

    def test_ok_flat_map(self):
        """Test flat_map with Ok."""
        result = Ok(5)
        mapped = result.flat_map(lambda x: Ok(x * 2))
        assert mapped.is_ok()
        assert mapped.get_or_else(0) == 10

    def test_ok_flat_map_to_error(self):
        """Test flat_map from Ok to Error."""
        result = Ok(5)
        mapped = result.flat_map(lambda x: Error("conversion failed"))
        assert mapped.is_error()

    def test_error_flat_map(self):
        """Test flat_map on Error."""
        result = Error("initial error")
        mapped = result.flat_map(lambda x: Ok(x * 2))
        assert mapped.is_error()

    def test_ok_bind(self):
        """Test bind (alias for flat_map)."""
        result = Ok(10)
        bound = result.bind(lambda x: Ok(x + 5))
        assert bound.get_or_else(0) == 15

    def test_ok_truthiness(self):
        """Test that Ok is truthy."""
        result = Ok(42)
        assert bool(result) is True
        assert result

    def test_error_truthiness(self):
        """Test that Error is falsy."""
        result = Error("fail")
        assert bool(result) is False
        assert not result

    def test_ok_to_option(self):
        """Test converting Ok to Option."""
        result = Ok(42)
        opt = result.to_option()
        assert opt.is_some()
        assert opt.get_or_else(0) == 42

    def test_error_to_option(self):
        """Test converting Error to Option."""
        result = Error("fail")
        opt = result.to_option()
        assert opt.is_nothing()

    def test_chained_result_operations(self):
        """Test chaining Result operations."""
        result = (Ok(5)
                  .map(lambda x: x * 2)
                  .flat_map(lambda x: Ok(x + 3) if x > 5 else Error("too small")))
        assert result.is_ok()
        assert result.get_or_else(0) == 13

    def test_chained_result_with_error(self):
        """Test chaining that results in Error."""
        result = (Ok(2)
                  .map(lambda x: x * 2)
                  .flat_map(lambda x: Ok(x + 3) if x > 5 else Error("too small")))
        assert result.is_error()


class TestTryResult:
    """Tests for try_result utility function."""

    def test_try_result_success(self):
        """Test try_result with successful function."""
        result = try_result(lambda: 42)
        assert result.is_ok()
        assert result.get_or_else(0) == 42

    def test_try_result_failure(self):
        """Test try_result with failing function."""
        result = try_result(lambda: 1 / 0)
        assert result.is_error()
        assert isinstance(result.error, ZeroDivisionError)

    def test_try_result_with_error_handler(self):
        """Test try_result with custom error handler."""
        result = try_result(
            lambda: int("not a number"),
            error_handler=lambda e: f"Parse error: {type(e).__name__}"
        )
        assert result.is_error()
        assert result.error == "Parse error: ValueError"

    def test_try_result_complex_operation(self):
        """Test try_result with complex operation."""
        def risky_operation():
            data = {"key": 42}
            return data["key"] * 2

        result = try_result(risky_operation)
        assert result.is_ok()
        assert result.get_or_else(0) == 84

    def test_try_result_key_error(self):
        """Test try_result catching KeyError."""
        def risky_operation():
            data = {"key": 42}
            return data["missing"]

        result = try_result(risky_operation)
        assert result.is_error()
        assert isinstance(result.error, KeyError)


class TestMonadLaws:
    """Tests to verify monad laws for Option and Result."""

    def test_option_left_identity(self):
        """Test left identity: Some(a).flat_map(f) == f(a)"""
        a = 5
        f = lambda x: Some(x * 2)
        
        left = Some(a).flat_map(f)
        right = f(a)
        
        assert left.get_or_else(0) == right.get_or_else(0)

    def test_option_right_identity(self):
        """Test right identity: m.flat_map(Some) == m"""
        m = Some(5)
        
        result = m.flat_map(lambda x: Some(x))
        
        assert result.get_or_else(0) == m.get_or_else(0)

    def test_option_associativity(self):
        """Test associativity: m.flat_map(f).flat_map(g) == m.flat_map(lambda x: f(x).flat_map(g))"""
        m = Some(5)
        f = lambda x: Some(x * 2)
        g = lambda x: Some(x + 3)
        
        left = m.flat_map(f).flat_map(g)
        right = m.flat_map(lambda x: f(x).flat_map(g))
        
        assert left.get_or_else(0) == right.get_or_else(0)

    def test_result_left_identity(self):
        """Test left identity for Result."""
        a = 5
        f = lambda x: Ok(x * 2)
        
        left = Ok(a).flat_map(f)
        right = f(a)
        
        assert left.get_or_else(0) == right.get_or_else(0)

    def test_result_right_identity(self):
        """Test right identity for Result."""
        m = Ok(5)
        
        result = m.flat_map(lambda x: Ok(x))
        
        assert result.get_or_else(0) == m.get_or_else(0)

    def test_result_associativity(self):
        """Test associativity for Result."""
        m = Ok(5)
        f = lambda x: Ok(x * 2)
        g = lambda x: Ok(x + 3)
        
        left = m.flat_map(f).flat_map(g)
        right = m.flat_map(lambda x: f(x).flat_map(g))
        
        assert left.get_or_else(0) == right.get_or_else(0)


class TestEdgeCases:
    """Tests for edge cases and special scenarios."""

    def test_option_with_none_value_in_some(self):
        """Test Some containing None when explicitly allowed."""
        opt = Some(None)
        assert opt.is_some()
        assert opt.get_or_none() is None
        assert opt.get_or_else("default") is None

    def test_nested_options(self):
        """Test Option containing another Option."""
        inner = Some(42)
        outer = Some(inner)
        assert outer.is_some()
        result = outer.flat_map(lambda x: x)
        assert result.get_or_else(0) == 42

    def test_option_map_with_exception(self):
        """Test that exceptions in map propagate."""
        opt = Some(5)
        with pytest.raises(ZeroDivisionError):
            opt.map(lambda x: x / 0)

    def test_result_with_complex_error_type(self):
        """Test Result with custom error type."""
        error_data = {"code": 404, "message": "Not found"}
        result = Error(error_data)
        assert result.is_error()
        assert result.error["code"] == 404

    def test_option_equality(self):
        """Test Option equality."""
        assert Some(5) == Some(5)
        assert Some(5) != Some(6)
        assert Nothing() == Nothing()
        assert Some(5) != Nothing()

    def test_result_equality(self):
        """Test Result equality."""
        assert Ok(5) == Ok(5)
        assert Ok(5) != Ok(6)
        assert Error("fail") == Error("fail")
        assert Error("fail") != Error("other")
        assert Ok(5) != Error("fail")

    def test_option_repr(self):
        """Test Option string representation."""
        assert repr(Some(42)) == "Some(42)"
        assert repr(Nothing()) == "Nothing"

    def test_result_repr(self):
        """Test Result string representation."""
        assert repr(Ok(42)) == "Ok(42)"
        assert repr(Error("fail")) == "Error('fail')"

    def test_some_with_mutable_value(self):
        """Test Some with mutable value (list)."""
        opt = Some([1, 2, 3])
        result = opt.map(lambda x: x + [4])
        assert result.get_or_else([]) == [1, 2, 3, 4]

    def test_deeply_nested_flat_maps(self):
        """Test deeply nested flat_map operations."""
        result = (Some(1)
                  .flat_map(lambda x: Some(x + 1))
                  .flat_map(lambda x: Some(x * 2))
                  .flat_map(lambda x: Some(x - 1))
                  .flat_map(lambda x: Some(x * 10)))
        assert result.get_or_else(0) == 30
