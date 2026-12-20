#!/usr/bin/python3
"""Unit tests for the Place class."""
import os
import unittest
from models.base_model import BaseModel
from models.engine.file_storage import FileStorage
from models.place import Place


class TestPlace(unittest.TestCase):
    """Test cases for Place attributes and inheritance."""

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
        """Test Place inherits from BaseModel and has expected defaults."""
        p = Place()
        self.assertIsInstance(p, BaseModel)
        self.assertEqual(p.city_id, "")
        self.assertEqual(p.user_id, "")
        self.assertEqual(p.name, "")
        self.assertEqual(p.description, "")
        self.assertEqual(p.number_rooms, 0)
        self.assertEqual(p.number_bathrooms, 0)
        self.assertEqual(p.max_guest, 0)
        self.assertEqual(p.price_by_night, 0)
        self.assertEqual(p.latitude, 0.0)
        self.assertEqual(p.longitude, 0.0)
        self.assertEqual(p.amenity_ids, [])


if __name__ == "__main__":
    unittest.main()
