#!/usr/bin/python3
"""Defines the Review class inheriting from BaseModel."""
from models.base_model import BaseModel


class Review(BaseModel):
    """Represents a review for a place in the AirBnB clone."""

    place_id = ""
    user_id = ""
    text = ""
