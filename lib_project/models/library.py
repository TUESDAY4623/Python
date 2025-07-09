import json
from typing import Dict, List, Optional
from pathlib import Path

from .book import Book
from .user import User

class Library:
    """Manages the library's collection of books and users."""
    
    def __init__(self, book_file: str = 'books.json', user_file: str = 'users.json'):
        """Initialize the library with empty collections and load existing data.
        
        Args:
            book_file (str): Filename for book data
            user_file (str): Filename for user data
        """
        self._books: Dict[str, Book] = {}
        self._users: Dict[str, User] = {}
        self._data_file_books = book_file
        self._data_file_users = user_file
        self._load_data()
    
    def _load_data(self) -> None:
        """Load book and user data from JSON files."""
        try:
            # Load books
            if Path(self._data_file_books).exists():
                with open(self._data_file_books, 'r') as f:
                    books_data = json.load(f)
                    for book_dict in books_data.values():
                        book = Book(
                            _title=book_dict['title'],
                            _author=book_dict['author'],
                            _isbn=book_dict['isbn'],
                            _is_borrowed=book_dict['is_borrowed']
                        )
                        self._books[book.isbn] = book
            
            # Load users
            if Path(self._data_file_users).exists():
                with open(self._data_file_users, 'r') as f:
                    users_data = json.load(f)
                    for user_dict in users_data.values():
                        user = User(
                            _name=user_dict['name'],
                            _user_id=user_dict['user_id'],
                            _borrowed_books_isbns=user_dict['borrowed_books_isbns']
                        )
                        self._users[user.user_id] = user
                        
        except (json.JSONDecodeError, KeyError) as e:
            print(f"Error loading data: {e}")
            # Initialize with empty collections if loading fails
            self._books = {}
            self._users = {}
    
    def _save_data(self) -> None:
        """Save current book and user data to JSON files."""
        try:
            # Save books
            books_data = {isbn: book.to_dict() for isbn, book in self._books.items()}
            with open(self._data_file_books, 'w') as f:
                json.dump(books_data, f, indent=4)
            
            # Save users
            users_data = {user_id: user.to_dict() for user_id, user in self._users.items()}
            with open(self._data_file_users, 'w') as f:
                json.dump(users_data, f, indent=4)
                
        except IOError as e:
            print(f"Error saving data: {e}")
    
    def add_book(self, book: Book) -> bool:
        """Add a book to the library's collection.
        
        Args:
            book (Book): The book to add
            
        Returns:
            bool: True if book was added successfully, False if ISBN already exists
        """
        if book.isbn in self._books:
            return False
        self._books[book.isbn] = book
        self._save_data()
        return True
    
    def remove_book(self, isbn: str) -> bool:
        """Remove a book from the library's collection.
        
        Args:
            isbn (str): The ISBN of the book to remove
            
        Returns:
            bool: True if book was removed, False if not found or currently borrowed
        """
        if isbn not in self._books:
            return False
        
        book = self._books[isbn]
        if book.is_borrowed:
            return False
            
        del self._books[isbn]
        self._save_data()
        return True
    
    def register_user(self, user: User) -> bool:
        """Register a new user.
        
        Args:
            user (User): The user to register
            
        Returns:
            bool: True if user was registered successfully, False if user ID already exists
        """
        if user.user_id in self._users:
            return False
        self._users[user.user_id] = user
        self._save_data()
        return True
    
    def remove_user(self, user_id: str) -> bool:
        """Remove a user from the system.
        
        Args:
            user_id (str): The ID of the user to remove
            
        Returns:
            bool: True if user was removed, False if not found or has borrowed books
        """
        if user_id not in self._users:
            return False
            
        user = self._users[user_id]
        if user.borrowed_books_isbns:
            return False
            
        del self._users[user_id]
        self._save_data()
        return True
    
    def borrow_book(self, isbn: str, user_id: str) -> bool:
        """Borrow a book for a user.
        
        Args:
            isbn (str): The ISBN of the book to borrow
            user_id (str): The ID of the user borrowing the book
            
        Returns:
            bool: True if book was borrowed successfully, False otherwise
        """
        if isbn not in self._books or user_id not in self._users:
            return False
            
        book = self._books[isbn]
        user = self._users[user_id]
        
        if not book.borrow():
            return False
            
        user.add_borrowed_book_isbn(isbn)
        self._save_data()
        return True
    
    def return_book(self, isbn: str, user_id: str) -> bool:
        """Return a borrowed book.
        
        Args:
            isbn (str): The ISBN of the book to return
            user_id (str): The ID of the user returning the book
            
        Returns:
            bool: True if book was returned successfully, False otherwise
        """
        if isbn not in self._books or user_id not in self._users:
            return False
            
        book = self._books[isbn]
        user = self._users[user_id]
        
        if isbn not in user.borrowed_books_isbns:
            return False
            
        if not book.return_book():
            return False
            
        user.remove_borrowed_book_isbn(isbn)
        self._save_data()
        return True
    
    def search_book(self, query: str) -> List[Book]:
        """Search for books by title, author, or ISBN.
        
        Args:
            query (str): The search query (case-insensitive)
            
        Returns:
            List[Book]: List of matching Book objects
        """
        query = query.lower()
        matches = []
        
        for book in self._books.values():
            if (query in book.title.lower() or
                query in book.author.lower() or
                query in book.isbn.lower()):
                matches.append(book)
                
        return matches
    
    def display_all_books(self, show_available_only: bool = False) -> None:
        """Display all books in the library.
        
        Args:
            show_available_only (bool): If True, only show available books
        """
        if not self._books:
            print("No books in the library.")
            return
            
        print("\nLibrary Books:")
        print("-" * 50)
        
        for book in self._books.values():
            if not show_available_only or not book.is_borrowed:
                print(book)
    
    def display_all_users(self) -> None:
        """Display all registered users."""
        if not self._users:
            print("No registered users.")
            return
            
        print("\nRegistered Users:")
        print("-" * 50)
        
        for user in self._users.values():
            print(user)
    
    def display_user_borrowed_books(self, user_id: str) -> None:
        """Display books borrowed by a specific user.
        
        Args:
            user_id (str): The ID of the user
        """
        if user_id not in self._users:
            print(f"User with ID {user_id} not found.")
            return
            
        user = self._users[user_id]
        borrowed_isbns = user.borrowed_books_isbns
        
        if not borrowed_isbns:
            print(f"\nUser {user.name} has no borrowed books.")
            return
            
        print(f"\nBooks borrowed by {user.name}:")
        print("-" * 50)
        
        for isbn in borrowed_isbns:
            if isbn in self._books:
                print(self._books[isbn]) 