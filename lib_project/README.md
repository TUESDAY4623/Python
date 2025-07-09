# Library Management System

A console-based library management system that allows librarians to manage books, users, and book borrowing operations.

## Features

- Add and remove books from the library's collection
- Register and deregister users
- Borrow and return books
- Search for books by title, author, or ISBN
- Display lists of all books, available books, and registered users
- View books borrowed by specific users
- Persistent data storage using JSON files

## Project Structure

```
library_management/
├── models/
│   ├── __init__.py
│   ├── book.py      # Book class implementation
│   ├── user.py      # User class implementation
│   └── library.py   # Library class implementation
├── library_management.py  # Main console interface
├── books.json       # Book data storage
├── users.json       # User data storage
└── README.md        # This file
```

## Requirements

- Python 3.7 or higher
- No external dependencies required

## Setup and Running

1. Clone or download this repository
2. Navigate to the project directory
3. Run the program:
   ```bash
   python library_management.py
   ```

## Usage

The program provides a menu-driven interface with the following options:

1. Add Book
2. Remove Book
3. Register User
4. Remove User
5. Borrow Book
6. Return Book
7. Search Books
8. Display All Books
9. Display Available Books
10. Display All Users
11. Display User's Borrowed Books
0. Exit

Follow the on-screen prompts to perform various operations.

## Data Persistence

The system automatically saves all changes to two JSON files:
- `books.json`: Stores book information
- `users.json`: Stores user information and borrowing records

These files are created automatically when you first run the program and are updated whenever changes are made to the library's data.

## Error Handling

The system includes robust error handling for:
- Invalid user input
- Duplicate ISBNs and user IDs
- Attempting to remove borrowed books
- Attempting to remove users with borrowed books
- File I/O operations
- Keyboard interrupts

## Implementation Details

The project demonstrates several Object-Oriented Programming concepts:
- Class and object design
- Encapsulation using private-like attributes
- Properties and getters/setters
- Object relationships
- Magic methods
- Error handling
- Data persistence 