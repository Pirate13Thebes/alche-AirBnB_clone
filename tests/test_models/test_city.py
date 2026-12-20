#!/usr/bin/python3
"""Unit tests for the City class."""
import os
import unittest
from models.base_model import BaseModel
from models.city import City
from models.engine.file_storage import FileStorage


class TestCity(unittest.TestCase):
    """Test cases for City attributes and inheritance."""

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
        """Test City inherits from BaseModel and has expected defaults."""
        c = City()
        self.assertIsInstance(c, BaseModel)
        self.assertEqual(c.state_id, "")
        self.assertEqual(c.name, "")


if __name__ == "__main__":
    unittest.main()
