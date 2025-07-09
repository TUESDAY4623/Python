from dataclasses import dataclass, field
from typing import Dict, List

@dataclass
class User:
    """Represents a user in the library system."""
    
    _name: str
    _user_id: str
    _borrowed_books_isbns: List[str] = field(default_factory=list)
    
    @property
    def name(self) -> str:
        """Get the user's name."""
        return self._name
    
    @property
    def user_id(self) -> str:
        """Get the user's ID."""
        return self._user_id
    
    @property
    def borrowed_books_isbns(self) -> List[str]:
        """Get a copy of the list of borrowed book ISBNs."""
        return self._borrowed_books_isbns.copy()
    
    def add_borrowed_book_isbn(self, isbn: str) -> None:
        """Add a book ISBN to the user's borrowed books list if not already present.
        
        Args:
            isbn (str): The ISBN of the book to add
        """
        if isbn not in self._borrowed_books_isbns:
            self._borrowed_books_isbns.append(isbn)
    
    def remove_borrowed_book_isbn(self, isbn: str) -> None:
        """Remove a book ISBN from the user's borrowed books list if present.
        
        Args:
            isbn (str): The ISBN of the book to remove
        """
        if isbn in self._borrowed_books_isbns:
            self._borrowed_books_isbns.remove(isbn)
    
    def __str__(self) -> str:
        """Return a user-friendly string representation of the user."""
        num_books = len(self._borrowed_books_isbns)
        return f"User: {self._name} (ID: {self._user_id}), Borrowed Books: {num_books}"
    
    def to_dict(self) -> Dict[str, str | List[str]]:
        """Convert user attributes to a dictionary for serialization.
        
        Returns:
            Dict[str, str | List[str]]: Dictionary containing user data
        """
        return {
            "name": self._name,
            "user_id": self._user_id,
            "borrowed_books_isbns": self._borrowed_books_isbns.copy()
        } 