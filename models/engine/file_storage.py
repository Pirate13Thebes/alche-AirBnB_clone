#!/usr/bin/python3
"""Defines the FileStorage class for JSON serialization and deserialization."""
import json
import os


class FileStorage:
    """Serializes instances to a JSON file and deserializes them back."""

    __file_path = "file.json"
    __objects = {}

    def all(self):
        """Return the dictionary of stored objects."""
        return FileStorage.__objects

    def new(self, obj):
        """Add an object to __objects with key <obj class name>.id."""
        key = "{}.{}".format(obj.__class__.__name__, obj.id)
        FileStorage.__objects[key] = obj

    def save(self):
        """Serialize __objects to the JSON file at __file_path."""
        serialized = {
            key: obj.to_dict() for key, obj in FileStorage.__objects.items()
        }
        with open(FileStorage.__file_path, "w", encoding="utf-8") as f:
            json.dump(serialized, f)

    def reload(self):
        """Deserialize the JSON file to __objects if the file exists."""
        if not os.path.exists(FileStorage.__file_path):
            return

        from models.base_model import BaseModel
        from models.user import User
        from models.state import State
        from models.city import City
        from models.amenity import Amenity
        from models.place import Place
        from models.review import Review

        classes = {
            "BaseModel": BaseModel,
            "User": User,
            "State": State,
            "City": City,
            "Amenity": Amenity,
            "Place": Place,
            "Review": Review,
        }

        with open(FileStorage.__file_path, "r", encoding="utf-8") as f:
            data = json.load(f)
        for key, value in data.items():
            cls_name = value.get("__class__")
            if cls_name in classes:
                FileStorage.__objects[key] = classes[cls_name](**value)
