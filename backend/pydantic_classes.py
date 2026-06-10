from datetime import datetime, date, time
from typing import Any, List, Optional, Union, Set
from enum import Enum
from pydantic import BaseModel, field_validator


############################################
# Enumerations are defined here
############################################

class Genre(Enum):
    Philosophy = "Philosophy"
    Fantasy = "Fantasy"
    Cookbooks = "Cookbooks"
    Thriller = "Thriller"
    Horror = "Horror"
    Technology = "Technology"
    Poetry = "Poetry"
    Adventure = "Adventure"
    Romance = "Romance"
    History = "History"

############################################
# Classes are defined here
############################################
class AuthorCreate(BaseModel):
    birth: date
    name: str
    books: Optional[List[int]] = None  # N:M Relationship (optional)


class LibraryCreate(BaseModel):
    telephone: str
    name: str
    address: str
    web_page: str
    books: Optional[List[int]] = None  # N:M Relationship (optional)


class BookCreate(BaseModel):
    title: str
    pages: int
    genre: Genre
    price: float
    stock: int
    release: date
    library: List[int]  # N:M Relationship
    authors: List[int]  # N:M Relationship

    @field_validator('pages')
    @classmethod
    def validate_pages_1(cls, v):
        """OCL Constraint: inv1"""
        if not (v > 10):
            raise ValueError('pages must be > 10')
        return v

