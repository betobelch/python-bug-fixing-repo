"""
Run with:  pytest tests/ -v

Point pytest at either the `buggy/` or `solutions/` package by editing
IMPORT_FROM below (or by installing one of them as `exercises`).
By default this imports from `buggy`, so you should see failures —
your job is to fix the code in buggy/ until all tests pass.
"""
import sys
import os
import pytest

sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "buggy"))
# To check your fixed solutions instead, comment the line above and
# uncomment the line below:
# sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "solutions"))

from ex1_sum_range import sum_range
from ex2_add_item import add_item
from ex3_is_valid_price import is_valid_price
from ex4_factorial import factorial
from ex5_word_count import word_count
from ex6_binary_search import binary_search


class TestSumRange:
    def test_basic_inclusive(self):
        assert sum_range(1, 5) == 15

    def test_single_value(self):
        assert sum_range(3, 3) == 3

    def test_zero_to_zero(self):
        assert sum_range(0, 0) == 0


class TestAddItem:
    def test_no_basket_default_is_fresh(self):
        assert add_item("apple") == ["apple"]

    def test_calling_again_does_not_leak_state(self):
        add_item("apple")
        assert add_item("banana") == ["banana"]

    def test_explicit_basket(self):
        assert add_item("kiwi", ["mango"]) == ["mango", "kiwi"]


class TestIsValidPrice:
    def test_positive_float(self):
        assert is_valid_price(9.99) is True

    def test_zero_is_invalid(self):
        assert is_valid_price(0) is False

    def test_negative_is_invalid(self):
        assert is_valid_price(-5) is False

    def test_none_is_invalid(self):
        assert is_valid_price(None) is False

    def test_string_is_invalid(self):
        assert is_valid_price("10") is False


class TestFactorial:
    def test_zero(self):
        assert factorial(0) == 1

    def test_one(self):
        assert factorial(1) == 1

    def test_five(self):
        assert factorial(5) == 120


class TestWordCount:
    def test_basic_counts_case_insensitive_and_punctuation(self):
        result = word_count("The cat sat. The CAT ran!")
        assert result == {"the": 2, "cat": 2, "sat": 1, "ran": 1}

    def test_empty_string(self):
        assert word_count("") == {}


class TestBinarySearch:
    @pytest.mark.parametrize(
        "arr,target,expected",
        [
            ([1, 3, 5, 7, 9, 11], 7, 3),
            ([1, 3, 5, 7, 9, 11], 1, 0),
            ([1, 3, 5, 7, 9, 11], 11, 5),
            ([1, 3, 5, 7, 9, 11], 12, -1),
            ([], 5, -1),
            ([5], 5, 0),
        ],
    )
    def test_binary_search(self, arr, target, expected):
        assert binary_search(arr, target) == expected
