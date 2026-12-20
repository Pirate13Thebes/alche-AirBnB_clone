#!/usr/bin/python3
"""Unit tests for the BaseModel class."""
from datetime import datetime
import os
import time
import unittest
from models.base_model import BaseModel
from models.engine.file_storage import FileStorage


class TestBaseModel(unittest.TestCase):
    """Test cases for BaseModel instantiation, methods, and serialization."""

    def setUp(self):
        """Reset FileStorage objects before each test."""
        FileStorage._FileStorage__objects = {}
        if os.path.exists("file.json"):
            os.remove("file.json")

    def tearDown(self):
        """Clean up file.json after each test."""
        if os.path.exists("file.json"):
            os.remove("file.json")

    def test_init_no_kwargs(self):
        """Test creating BaseModel without kwargs assigns id and timestamps."""
        m1 = BaseModel()
        m2 = BaseModel()
        self.assertIsInstance(m1.id, str)
        self.assertNotEqual(m1.id, m2.id)
        self.assertIsInstance(m1.created_at, datetime)
        self.assertIsInstance(m1.updated_at, datetime)

    def test_init_with_kwargs(self):
        """Test recreating BaseModel from a to_dict() dictionary."""
        m1 = BaseModel()
        m1.name = "My_First_Model"
        m1.my_number = 89
        m1_dict = m1.to_dict()
        m2 = BaseModel(**m1_dict)
        self.assertEqual(m1.id, m2.id)
        self.assertEqual(m1.created_at, m2.created_at)
        self.assertEqual(m1.updated_at, m2.updated_at)
        self.assertEqual(m2.name, "My_First_Model")
        self.assertEqual(m2.my_number, 89)
        self.assertIsNot(m1, m2)
        self.assertNotIn("__class__", m2.__dict__)

    def test_str_representation(self):
        """Test __str__ output format."""
        m = BaseModel()
        expected = "[BaseModel] ({}) {}".format(m.id, m.__dict__)
        self.assertEqual(str(m), expected)

    def test_save_updates_updated_at_and_writes_file(self):
        """Test save() updates updated_at and persists to file.json."""
        m = BaseModel()
        old_updated_at = m.updated_at
        time.sleep(0.01)
        m.save()
        self.assertGreater(m.updated_at, old_updated_at)
        self.assertTrue(os.path.exists("file.json"))

    def test_to_dict(self):
        """Test to_dict() includes __class__ and ISO-formatted datetimes."""
        m = BaseModel()
        m.name = "Test"
        d = m.to_dict()
        self.assertEqual(d["__class__"], "BaseModel")
        self.assertEqual(d["id"], m.id)
        self.assertEqual(d["name"], "Test")
        self.assertEqual(d["created_at"], m.created_at.isoformat())
        self.assertEqual(d["updated_at"], m.updated_at.isoformat())
        self.assertIsInstance(d["created_at"], str)
        self.assertIsInstance(d["updated_at"], str)


if __name__ == "__main__":
    unittest.main()
