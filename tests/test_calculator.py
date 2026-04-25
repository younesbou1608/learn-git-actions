# tests/test_calculator.py
"""Tests de la calculatrice"""

import pytest
from src.calculator import add, subtract, multiply, divide


def test_add():
    """Test que l'addition fonctionne"""
    assert add(2, 3) == 5
    assert add(-1, 1) == 0


def test_subtract():
    """Test que la soustraction fonctionne"""
    assert subtract(5, 3) == 2
    assert subtract(0, 5) == -5


def test_multiply():
    """Test que la multiplication fonctionne"""
    assert multiply(3, 4) == 12
    assert multiply(0, 100) == 0


def test_divide():
    """Test que la division fonctionne"""
    assert divide(10, 2) == 5
    assert divide(9, 3) == 3


def test_divide_by_zero():
    """Test qu'une division par zéro lève une erreur"""
    with pytest.raises(ValueError):
        divide(10, 0)