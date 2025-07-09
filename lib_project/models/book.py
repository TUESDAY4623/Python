from dataclasses import dataclass
from typing import Dict

@dataclass
class Book:
    """Represents a book in the library system."""
    
    _title: str
    _author: str
    _isbn: str
    _is_borrowed: bool = False
    
    @property
    def title(self) -> str:
        """Get the book's title."""
        return self._title
    
    @property
    def author(self) -> str:
        """Get the book's author."""
        return self._author
    
    @property
    def isbn(self) -> str:
        """Get the book's ISBN."""
        return self._isbn
    
    @property
    def is_borrowed(self) -> bool:
        """Get the book's borrowed status."""
        return self._is_borrowed
    
    @is_borrowed.setter
    def is_borrowed(self, value: bool) -> None:
        """Set the book's borrowed status."""
        if not isinstance(value, bool):
            raise ValueError("is_borrowed must be a boolean value")
        self._is_borrowed = value
    
    def borrow(self) -> bool:
        """Attempt to borrow the book.
        
        Returns:
            bool: True if book was successfully borrowed, False if already borrowed
        """
        if self._is_borrowed:
            return False
        self._is_borrowed = True
        return True
    
    def return_book(self) -> bool:
        """Attempt to return the book.
        
        Returns:
            bool: True if book was successfully returned, False if not borrowed
        """
        if not self._is_borrowed:
            return False
        self._is_borrowed = False
        return True
    
    def __str__(self) -> str:
        """Return a user-friendly string representation of the book."""
        status = "Borrowed" if self._is_borrowed else "Available"
        return f"Title: {self._title}, Author: {self._author}, ISBN: {self._isbn}, Status: {status}"
    
    def to_dict(self) -> Dict[str, str | bool]:
        """Convert book attributes to a dictionary for serialization.
        
        Returns:
            Dict[str, str | bool]: Dictionary containing book data
        """
        return {
            "title": self._title,
            "author": self._author,
            "isbn": self._isbn,
            "is_borrowed": self._is_borrowed
        } 