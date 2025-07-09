from models import Book, User, Library

def get_user_input(prompt: str) -> str:
    """Get user input with proper error handling."""
    while True:
        try:
            return input(prompt).strip()
        except KeyboardInterrupt:
            print("\nOperation cancelled by user.")
            return ""

def add_book_menu(library: Library) -> None:
    """Handle the add book menu."""
    print("\n=== Add New Book ===")
    
    title = get_user_input("Enter book title: ")
    if not title:
        return
        
    author = get_user_input("Enter book author: ")
    if not author:
        return
        
    isbn = get_user_input("Enter book ISBN: ")
    if not isbn:
        return
    
    book = Book(_title=title, _author=author, _isbn=isbn)
    
    if library.add_book(book):
        print(f"\nBook '{title}' added successfully!")
    else:
        print("\nError: Book with this ISBN already exists.")

def remove_book_menu(library: Library) -> None:
    """Handle the remove book menu."""
    print("\n=== Remove Book ===")
    
    isbn = get_user_input("Enter book ISBN to remove: ")
    if not isbn:
        return
    
    if library.remove_book(isbn):
        print("\nBook removed successfully!")
    else:
        print("\nError: Book not found or currently borrowed.")

def register_user_menu(library: Library) -> None:
    """Handle the register user menu."""
    print("\n=== Register New User ===")
    
    name = get_user_input("Enter user name: ")
    if not name:
        return
        
    user_id = get_user_input("Enter user ID: ")
    if not user_id:
        return
    
    user = User(_name=name, _user_id=user_id)
    
    if library.register_user(user):
        print(f"\nUser '{name}' registered successfully!")
    else:
        print("\nError: User with this ID already exists.")

def remove_user_menu(library: Library) -> None:
    """Handle the remove user menu."""
    print("\n=== Remove User ===")
    
    user_id = get_user_input("Enter user ID to remove: ")
    if not user_id:
        return
    
    if library.remove_user(user_id):
        print("\nUser removed successfully!")
    else:
        print("\nError: User not found or has borrowed books.")

def borrow_book_menu(library: Library) -> None:
    """Handle the borrow book menu."""
    print("\n=== Borrow Book ===")
    
    isbn = get_user_input("Enter book ISBN: ")
    if not isbn:
        return
        
    user_id = get_user_input("Enter user ID: ")
    if not user_id:
        return
    
    if library.borrow_book(isbn, user_id):
        print("\nBook borrowed successfully!")
    else:
        print("\nError: Book or user not found, or book already borrowed.")

def return_book_menu(library: Library) -> None:
    """Handle the return book menu."""
    print("\n=== Return Book ===")
    
    isbn = get_user_input("Enter book ISBN: ")
    if not isbn:
        return
        
    user_id = get_user_input("Enter user ID: ")
    if not user_id:
        return
    
    if library.return_book(isbn, user_id):
        print("\nBook returned successfully!")
    else:
        print("\nError: Book or user not found, or book not borrowed by this user.")

def search_book_menu(library: Library) -> None:
    """Handle the search book menu."""
    print("\n=== Search Books ===")
    
    query = get_user_input("Enter search query (title, author, or ISBN): ")
    if not query:
        return
    
    matches = library.search_book(query)
    
    if matches:
        print(f"\nFound {len(matches)} matching books:")
        print("-" * 50)
        for book in matches:
            print(book)
    else:
        print("\nNo matching books found.")

def display_user_books_menu(library: Library) -> None:
    """Handle the display user's borrowed books menu."""
    print("\n=== User's Borrowed Books ===")
    
    user_id = get_user_input("Enter user ID: ")
    if not user_id:
        return
    
    library.display_user_borrowed_books(user_id)

def main_menu() -> None:
    """Display the main menu and handle user choices."""
    library = Library()
    
    while True:
        print("\n=== Library Management System ===")
        print("1. Add Book")
        print("2. Remove Book")
        print("3. Register User")
        print("4. Remove User")
        print("5. Borrow Book")
        print("6. Return Book")
        print("7. Search Books")
        print("8. Display All Books")
        print("9. Display Available Books")
        print("10. Display All Users")
        print("11. Display User's Borrowed Books")
        print("0. Exit")
        
        choice = get_user_input("\nEnter your choice (0-11): ")
        
        if choice == "0":
            print("\nThank you for using the Library Management System!")
            break
            
        elif choice == "1":
            add_book_menu(library)
        elif choice == "2":
            remove_book_menu(library)
        elif choice == "3":
            register_user_menu(library)
        elif choice == "4":
            remove_user_menu(library)
        elif choice == "5":
            borrow_book_menu(library)
        elif choice == "6":
            return_book_menu(library)
        elif choice == "7":
            search_book_menu(library)
        elif choice == "8":
            library.display_all_books()
        elif choice == "9":
            library.display_all_books(show_available_only=True)
        elif choice == "10":
            library.display_all_users()
        elif choice == "11":
            display_user_books_menu(library)
        else:
            print("\nInvalid choice. Please try again.")

if __name__ == "__main__":
    try:
        main_menu()
    except KeyboardInterrupt:
        print("\n\nProgram terminated by user.")
    except Exception as e:
        print(f"\nAn unexpected error occurred: {e}") 