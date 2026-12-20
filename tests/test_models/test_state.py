#!/usr/bin/python3
"""Unit tests for the State class."""
import os
import unittest
from models.base_model import BaseModel
from models.engine.file_storage import FileStorage
from models.state import State


class TestState(unittest.TestCase):
    """Test cases for State attributes and inheritance."""

    def setUp(self):
        """Reset storage before each test."""
        FileStorage._FileStorage__objects = {}
        if os.path.exists("file.json"):
            os.remove("file.json")

    def tearDown(self):
        """Clean up file.json after each test."""
        if os.path.exists("file.json"):
            os.remove("file.json")

    def test_inheritance_and_defaults(self):
        """Test State inherits from BaseModel and has name attribute."""
        s = State()
        self.assertIsInstance(s, BaseModel)
        self.assertEqual(s.name, "")


if __name__ == "__main__":
    unittest.main()
