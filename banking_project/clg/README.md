# Banking System Project

## Overview
This is a comprehensive banking system implementation in Python that demonstrates Object-Oriented Programming (OOP) principles including inheritance, polymorphism, encapsulation, and abstraction. The system provides a console-based interface for managing customers, accounts, and banking operations.

## Project Structure
```
banking_project/clg/
├── abc.py              # Abstract Account class implementation
├── my_uuid.py          # UUID generation examples
├── accounts.json       # Account data storage
├── customers.json      # Customer data storage
└── README.md          # This file
```

## Features

### 1. Account Management
- **Abstract Base Class**: `Account` class with abstract methods
- **Account Types**:
  - **Savings Account**: With interest rate functionality
  - **Checking Account**: With overdraft limit support
- **Operations**: Deposit, withdraw, transfer funds
- **Interest Application**: Automatic interest calculation for savings accounts

### 2. Customer Management
- Customer registration and management
- Multiple accounts per customer
- Customer details tracking (ID, name, address)

### 3. Banking Operations
- **Deposit**: Add funds to any account
- **Withdraw**: Remove funds (with overdraft protection for checking accounts)
- **Transfer**: Move funds between accounts
- **Interest Application**: Apply interest to all savings accounts

### 4. Data Persistence
- JSON-based data storage
- Automatic data saving after operations
- Data persistence between application runs

## File Descriptions

### abc.py
Contains the abstract `Account` class implementation:
```python
class Account(ABC):
    # Abstract methods that must be implemented by child classes
    @abstractmethod
    def deposit(self, amount: float) -> bool:
        pass

    @abstractmethod
    def withdraw(self, amount: float) -> bool:
        pass
```

### my_uuid.py
Demonstrates various UUID generation methods:
- `uuid.uuid4()`: Random UUID generation
- `uuid.uuid1()`: Timestamp-based UUID
- `uuid.uuid3()`: MD5 hash-based UUID
- `uuid.uuid5()`: SHA-1 hash-based UUID

### accounts.json
Stores account information in JSON format:
```json
{
    "account_number": "a1b2c3d4",
    "account_holder_id": "CUST001",
    "balance": 5000.0,
    "type": "savings",
    "interest_rate": 0.01
}
```

### customers.json
Stores customer information in JSON format:
```json
{
    "customer_id": "CUST001",
    "name": "Rahul Sharma",
    "address": "123 Main Street, Delhi",
    "account_numbers": ["a1b2c3d4", "e5f6g7h8"]
}
```

## Sample Data

### Current Customers
1. **Rahul Sharma** (CUST001)
   - Address: 123 Main Street, Delhi
   - Accounts: 2 (1 savings, 1 checking)

2. **Priya Patel** (CUST002)
   - Address: 456 Park Avenue, Mumbai
   - Accounts: 1 (savings)

3. **Utkarsh Singh** (123456789)
   - Address: A-29
   - Accounts: 1 (savings)

### Current Accounts
1. **Savings Account** (a1b2c3d4)
   - Holder: Rahul Sharma
   - Balance: $5,000.00
   - Interest Rate: 1%

2. **Checking Account** (e5f6g7h8)
   - Holder: Rahul Sharma
   - Balance: $10,000.00
   - Overdraft Limit: $1,000.00

3. **Savings Account** (i9j0k1l2)
   - Holder: Priya Patel
   - Balance: $10,000.00
   - Interest Rate: 1.5%

4. **Savings Account** (2f06187e)
   - Holder: Utkarsh Singh
   - Balance: $3,000.00
   - Interest Rate: 10%

## OOP Concepts Demonstrated

### 1. Abstraction
- Abstract `Account` class with abstract methods
- Common interface for different account types

### 2. Inheritance
- `SavingsAccount` and `CheckingAccount` inherit from `Account`
- Method overriding for specific behaviors

### 3. Polymorphism
- Same interface (`deposit`, `withdraw`) for different account types
- Different implementations based on account type

### 4. Encapsulation
- Private attributes with public properties
- Controlled access to data through methods

## Technical Implementation

### Dependencies
- Python 3.7+
- Built-in modules: `abc`, `json`, `uuid`, `typing`

### Key Features
- **Type Hints**: Full type annotation support
- **Error Handling**: Comprehensive exception handling
- **Data Validation**: Input validation and error checking
- **Unique IDs**: UUID-based account number generation
- **File I/O**: JSON-based data persistence

### Design Patterns
- **Abstract Factory**: Account creation based on type
- **Strategy Pattern**: Different withdrawal strategies for account types
- **Observer Pattern**: Automatic data saving after operations

## Usage Examples

### Creating a Customer
```python
customer = Customer("CUST003", "John Doe", "789 Oak Street")
bank.add_customer(customer)
```

### Creating an Account
```python
# Savings Account
account = bank.create_account("CUST001", "savings", 1000.0, interest_rate=0.02)

# Checking Account
account = bank.create_account("CUST001", "checking", 500.0, overdraft_limit=200.0)
```

### Performing Transactions
```python
# Deposit
bank.deposit("a1b2c3d4", 500.0)

# Withdraw
bank.withdraw("e5f6g7h8", 200.0)

# Transfer
bank.transfer_funds("a1b2c3d4", "e5f6g7h8", 1000.0)
```

## Future Enhancements
1. **Database Integration**: Replace JSON with SQL database
2. **Web Interface**: Add web-based UI
3. **Transaction History**: Track all transactions
4. **Interest Scheduling**: Automatic interest application
5. **Account Statements**: Generate monthly statements
6. **Security Features**: Password protection, encryption
7. **Multi-currency Support**: Handle different currencies
8. **Loan Management**: Add loan account types

## Contributing
Feel free to contribute to this project by:
1. Adding new features
2. Improving error handling
3. Enhancing the user interface
4. Adding unit tests
5. Optimizing performance

## License
This project is open source and available under the MIT License.