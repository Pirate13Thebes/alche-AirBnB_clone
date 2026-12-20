#!/usr/bin/python3
"""Unit tests for the FileStorage engine."""
import json
import os
import unittest
from models import storage
from models.base_model import BaseModel
from models.user import User
from models.state import State
from models.city import City
from models.amenity import Amenity
from models.place import Place
from models.review import Review
from models.engine.file_storage import FileStorage


class TestFileStorage(unittest.TestCase):
    """Test cases for FileStorage serialization and deserialization."""

    def setUp(self):
        """Reset storage objects and remove existing file.json."""
        FileStorage._FileStorage__objects = {}
        if os.path.exists("file.json"):
            os.remove("file.json")

    def tearDown(self):
        """Clean up file.json after each test."""
        if os.path.exists("file.json"):
            os.remove("file.json")

    def test_all_returns_dict(self):
        """Test all() returns the __objects dictionary."""
        self.assertIsInstance(storage.all(), dict)

    def test_new_adds_object(self):
        """Test new() registers an object with <ClassName>.<id> key."""
        bm = BaseModel()
        key = "BaseModel.{}".format(bm.id)
        self.assertIn(key, storage.all())
        self.assertIs(storage.all()[key], bm)

    def test_save_and_reload_all_models(self):
        """Test save() and reload() persist and restore all model types."""
        instances = [
            BaseModel(),
            User(),
            State(),
            City(),
            Amenity(),
            Place(),
            Review(),
        ]
        storage.save()
        self.assertTrue(os.path.exists("file.json"))
        with open("file.json", "r", encoding="utf-8") as f:
            raw = json.load(f)
        self.assertEqual(len(raw), len(instances))

        FileStorage._FileStorage__objects = {}
        storage.reload()
        reloaded = storage.all()
        self.assertEqual(len(reloaded), len(instances))
        for obj in instances:
            key = "{}.{}".format(type(obj).__name__, obj.id)
            self.assertIn(key, reloaded)
            self.assertIsInstance(reloaded[key], type(obj))

    def test_reload_no_file_does_not_raise(self):
        """Test reload() does nothing when file.json does not exist."""
        FileStorage._FileStorage__objects = {}
        storage.reload()
        self.assertEqual(storage.all(), {})


if __name__ == "__main__":
    unittest.main()
