#!/usr/bin/python3
"""Defines the HBNBCommand console interpreter for the AirBnB clone."""
import cmd
import shlex
from models import storage
from models.base_model import BaseModel
from models.user import User
from models.state import State
from models.city import City
from models.amenity import Amenity
from models.place import Place
from models.review import Review


CLASSES = {
    "BaseModel": BaseModel,
    "User": User,
    "State": State,
    "City": City,
    "Amenity": Amenity,
    "Place": Place,
    "Review": Review,
}


def _cast_value(obj, attr_name, raw_val, was_quoted=False):
    """Cast raw_val to the attribute's type or infer int/float/str."""
    if hasattr(obj, attr_name):
        target_type = type(getattr(obj, attr_name))
        if target_type in (int, float, str):
            try:
                return target_type(raw_val)
            except ValueError:
                return raw_val
    if was_quoted:
        return raw_val
    for converter in (int, float):
        try:
            return converter(raw_val)
        except ValueError:
            continue
    return raw_val


class HBNBCommand(cmd.Cmd):
    """Command interpreter for managing AirBnB clone objects."""

    prompt = "(hbnb) "

    def emptyline(self):
        """Do nothing when an empty line is entered."""
        pass

    def do_quit(self, arg):
        """Quit command to exit the program"""
        return True

    def do_EOF(self, arg):
        """EOF command to exit the program"""
        print()
        return True

    def _get_instance(self, args):
        """Validate class name and id, returning (key, obj) or (None, None)."""
        if not args:
            print("** class name missing **")
            return None, None
        cls_name = args[0]
        if cls_name not in CLASSES:
            print("** class doesn't exist **")
            return None, None
        if len(args) < 2:
            print("** instance id missing **")
            return None, None
        key = "{}.{}".format(cls_name, args[1])
        obj = storage.all().get(key)
        if obj is None:
            print("** no instance found **")
            return None, None
        return key, obj

    def do_create(self, arg):
        """Create a new instance of a class, save it, and print its id."""
        args = shlex.split(arg)
        if not args:
            print("** class name missing **")
            return
        cls_name = args[0]
        if cls_name not in CLASSES:
            print("** class doesn't exist **")
            return
        obj = CLASSES[cls_name]()
        obj.save()
        print(obj.id)

    def do_show(self, arg):
        """Print the string representation of an instance by class and id."""
        args = shlex.split(arg)
        _, obj = self._get_instance(args)
        if obj is not None:
            print(obj)

    def do_destroy(self, arg):
        """Delete an instance based on class name and id and save."""
        args = shlex.split(arg)
        key, obj = self._get_instance(args)
        if obj is not None:
            del storage.all()[key]
            storage.save()

    def do_all(self, arg):
        """Print string representations of all instances or by class name."""
        args = shlex.split(arg)
        if args and args[0] not in CLASSES:
            print("** class doesn't exist **")
            return
        objs = storage.all().values()
        if args:
            cls_name = args[0]
            result = [
                str(obj) for obj in objs if type(obj).__name__ == cls_name
            ]
        else:
            result = [str(obj) for obj in objs]
        print(result)

    def do_update(self, arg):
        """Update an instance attribute based on class name and id."""
        try:
            args = shlex.split(arg)
        except ValueError:
            args = arg.split()

        _, obj = self._get_instance(args)
        if obj is None:
            return
        if len(args) < 3:
            print("** attribute name missing **")
            return
        if len(args) < 4:
            print("** value missing **")
            return

        attr_name = args[2]
        raw_val = args[3]
        was_quoted = '"{}"'.format(raw_val) in arg
        value = _cast_value(obj, attr_name, raw_val, was_quoted=was_quoted)
        setattr(obj, attr_name, value)
        obj.save()


if __name__ == '__main__':
    HBNBCommand().cmdloop()
