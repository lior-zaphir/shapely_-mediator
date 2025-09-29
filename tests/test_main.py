"""Tests for the main module."""

import pytest
from my_python_project.main import greet


def test_greet_default():
    """Test greet function with default argument."""
    result = greet()
    assert result == "Hello, World!"


def test_greet_with_name():
    """Test greet function with custom name."""
    result = greet("Alice")
    assert result == "Hello, Alice!"


def test_greet_empty_string():
    """Test greet function with empty string."""
    result = greet("")
    assert result == "Hello, !"

