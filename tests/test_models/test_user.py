#!/usr/bin/python3
"""Unit tests for the User class."""
import os
import unittest
from models.base_model import BaseModel
from models.engine.file_storage import FileStorage
from models.user import User


class TestUser(unittest.TestCase):
    """Test cases for User attributes and inheritance."""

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
        """Test User inherits from BaseModel and has expected defaults."""
        u = User()
        self.assertIsInstance(u, BaseModel)
        self.assertEqual(u.email, "")
        self.assertEqual(u.password, "")
        self.assertEqual(u.first_name, "")
        self.assertEqual(u.last_name, "")

    def test_attributes_assignment(self):
        """Test assigning attributes on User and converting to dict."""
        u = User()
        u.email = "airbnb@mail.com"
        u.password = "root"
        u.first_name = "Betty"
        u.last_name = "Bar"
        d = u.to_dict()
        self.assertEqual(d["__class__"], "User")
        self.assertEqual(d["email"], "airbnb@mail.com")
        self.assertEqual(d["first_name"], "Betty")


if __name__ == "__main__":
    unittest.main()
