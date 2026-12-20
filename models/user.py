#!/usr/bin/python3
"""Defines the User class inheriting from BaseModel."""
from models.base_model import BaseModel


class User(BaseModel):
    """Represents a user in the AirBnB clone."""

    email = ""
    password = ""
    first_name = ""
    last_name = ""
