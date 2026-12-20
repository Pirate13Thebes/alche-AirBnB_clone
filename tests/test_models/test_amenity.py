#!/usr/bin/python3
"""Unit tests for the Amenity class."""
import os
import unittest
from models.amenity import Amenity
from models.base_model import BaseModel
from models.engine.file_storage import FileStorage


class TestAmenity(unittest.TestCase):
    """Test cases for Amenity attributes and inheritance."""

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
        """Test Amenity inherits from BaseModel and has name attribute."""
        a = Amenity()
        self.assertIsInstance(a, BaseModel)
        self.assertEqual(a.name, "")


if __name__ == "__main__":
    unittest.main()
