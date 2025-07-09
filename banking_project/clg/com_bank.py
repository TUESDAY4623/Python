import abc
import json
import uuid
from typing import Dict, List, Optional
from abc import ABC, abstractmethod

class Account(ABC):
    def __init__(self, account_number: str, account_holder_id: str, initial_balance: float = 0.0):
        self._account_number = account_number
        self._account_holder_id = account_holder_id
        self._balance = initial_balance

    @property
    def account_number(self) -> str:
        return self._account_number

    @property
    def balance(self) -> float:
        return self._balance

    @property
    def account_holder_id(self) -> str:
        return self._account_holder_id

    @abstractmethod
    def deposit(self, amount: float) -> bool:
        pass

    @abstractmethod
    def withdraw(self, amount: float) -> bool:
        pass

    def display_details(self) -> str:
        return f"Acc No: {self._account_number}, Balance: ${self._balance:.2f}"

    def to_dict(self) -> dict:
        return {
            'account_number': self._account_number,
            'account_holder_id': self._account_holder_id,
            'balance': self._balance
        }

class SavingsAccount(Account):
    def __init__(self, account_number: str, account_holder_id: str, initial_balance: float = 0.0, interest_rate: float = 0.01):
        super().__init__(account_number, account_holder_id, initial_balance)
        self._interest_rate = interest_rate

    @property
    def interest_rate(self) -> float:
        return self._interest_rate

    @interest_rate.setter
    def interest_rate(self, value: float):
        if value >= 0:
            self._interest_rate = value
        else:
            raise ValueError("Interest rate cannot be negative")

    def deposit(self, amount: float) -> bool:
        if amount > 0:
            self._balance += amount
            return True
        return False

    def withdraw(self, amount: float) -> bool:
        if amount > 0 and self._balance >= amount:
            self._balance -= amount
            return True
        return False

    def apply_interest(self) -> None:
        self._balance += self._balance * self._interest_rate

    def display_details(self) -> str:
        return f"{super().display_details()}, Type: Savings, Interest Rate: {self._interest_rate:.2%}"

    def to_dict(self) -> dict:
        data = super().to_dict()
        data.update({
            'type': 'savings',
            'interest_rate': self._interest_rate
        })
        return data

class CheckingAccount(Account):
    def __init__(self, account_number: str, account_holder_id: str, initial_balance: float = 0.0, overdraft_limit: float = 0.0):
        super().__init__(account_number, account_holder_id, initial_balance)
        self._overdraft_limit = overdraft_limit

    @property
    def overdraft_limit(self) -> float:
        return self._overdraft_limit

    @overdraft_limit.setter
    def overdraft_limit(self, value: float):
        if value >= 0:
            self._overdraft_limit = value
        else:
            raise ValueError("Overdraft limit cannot be negative")

    def deposit(self, amount: float) -> bool:
        if amount > 0:
            self._balance += amount
            return True
        return False

    def withdraw(self, amount: float) -> bool:
        if amount > 0 and (self._balance - amount) >= -self._overdraft_limit:
            self._balance -= amount
            return True
        return False

    def display_details(self) -> str:
        return f"{super().display_details()}, Type: Checking, Overdraft Limit: ${self._overdraft_limit:.2f}"

    def to_dict(self) -> dict:
        data = super().to_dict()
        data.update({
            'type': 'checking',
            'overdraft_limit': self._overdraft_limit
        })
        return data

class Customer:
    def __init__(self, customer_id: str, name: str, address: str):
        self._customer_id = customer_id
        self._name = name
        self._address = address
        self._account_numbers: List[str] = []

    @property
    def customer_id(self) -> str:
        return self._customer_id

    @property
    def name(self) -> str:
        return self._name

    @property
    def address(self) -> str:
        return self._address

    @address.setter
    def address(self, value: str):
        self._address = value

    @property
    def account_numbers(self) -> List[str]:
        return self._account_numbers.copy()

    def add_account_number(self, account_number: str) -> None:
        if account_number not in self._account_numbers:
            self._account_numbers.append(account_number)

    def remove_account_number(self, account_number: str) -> None:
        if account_number in self._account_numbers:
            self._account_numbers.remove(account_number)

    def display_details(self) -> str:
        return f"Customer ID: {self._customer_id}, Name: {self._name}, Address: {self._address}, Accounts: {len(self._account_numbers)}"

    def to_dict(self) -> dict:
        return {
            'customer_id': self._customer_id,
            'name': self._name,
            'address': self._address,
            'account_numbers': self._account_numbers
        }

class Bank:
    def __init__(self, customer_file: str = 'customers.json', account_file: str = 'accounts.json'):
        self._customers: Dict[str, Customer] = {}
        self._accounts: Dict[str, Account] = {}
        self._customer_file = customer_file
        self._account_file = account_file
        self._load_data()

    def _load_data(self) -> None:
        try:
            with open(self._customer_file, 'r') as f:
                customers_data = json.load(f)
                for customer_data in customers_data:
                    customer = Customer(
                        customer_data['customer_id'],
                        customer_data['name'],
                        customer_data['address']
                    )
                    customer._account_numbers = customer_data['account_numbers']
                    self._customers[customer.customer_id] = customer

            with open(self._account_file, 'r') as f:
                accounts_data = json.load(f)
                for account_data in accounts_data:
                    if account_data['type'] == 'savings':
                        account = SavingsAccount(
                            account_data['account_number'],
                            account_data['account_holder_id'],
                            account_data['balance'],
                            account_data['interest_rate']
                        )
                    else:  # checking account
                        account = CheckingAccount(
                            account_data['account_number'],
                            account_data['account_holder_id'],
                            account_data['balance'],
                            account_data['overdraft_limit']
                        )
                    self._accounts[account.account_number] = account
        except FileNotFoundError:
            # If files don't exist, start with empty data
            pass

    def _save_data(self) -> None:
        customers_data = [customer.to_dict() for customer in self._customers.values()]
        accounts_data = [account.to_dict() for account in self._accounts.values()]

        with open(self._customer_file, 'w') as f:
            json.dump(customers_data, f, indent=4)

        with open(self._account_file, 'w') as f:
            json.dump(accounts_data, f, indent=4)

    def add_customer(self, customer: Customer) -> bool:
        if customer.customer_id not in self._customers:
            self._customers[customer.customer_id] = customer
            self._save_data()
            return True
        return False

    def remove_customer(self, customer_id: str) -> bool:
        if customer_id in self._customers:
            customer = self._customers[customer_id]
            if not customer.account_numbers:  # Only remove if no accounts
                del self._customers[customer_id]
                self._save_data()
                return True
        return False

    def create_account(self, customer_id: str, account_type: str, initial_balance: float = 0.0, **kwargs) -> Optional[Account]:
        if customer_id not in self._customers:
            return None

        account_number = str(uuid.uuid4())[:8]  # Generate unique account number
        
        try:
            if account_type.lower() == 'savings':
                account = SavingsAccount(
                    account_number,
                    customer_id,
                    initial_balance,
                    kwargs.get('interest_rate', 0.01)
                )
            elif account_type.lower() == 'checking':
                account = CheckingAccount(
                    account_number,
                    customer_id,
                    initial_balance,
                    kwargs.get('overdraft_limit', 0.0)
                )
            else:
                return None

            self._accounts[account_number] = account
            self._customers[customer_id].add_account_number(account_number)
            self._save_data()
            return account
        except Exception:
            return None

    def deposit(self, account_number: str, amount: float) -> bool:
        if account_number in self._accounts:
            success = self._accounts[account_number].deposit(amount)
            if success:
                self._save_data()
            return success
        return False

    def withdraw(self, account_number: str, amount: float) -> bool:
        if account_number in self._accounts:
            success = self._accounts[account_number].withdraw(amount)
            if success:
                self._save_data()
            return success
        return False

    def transfer_funds(self, from_acc_num: str, to_acc_num: str, amount: float) -> bool:
        if from_acc_num in self._accounts and to_acc_num in self._accounts:
            if self.withdraw(from_acc_num, amount):
                if self.deposit(to_acc_num, amount):
                    return True
                # If deposit fails, reverse the withdrawal
                self.deposit(from_acc_num, amount)
        return False

    def get_customer_accounts(self, customer_id: str) -> List[Account]:
        if customer_id in self._customers:
            return [
                self._accounts[acc_num]
                for acc_num in self._customers[customer_id].account_numbers
                if acc_num in self._accounts
            ]
        return []

    def display_all_customers(self) -> None:
        for customer in self._customers.values():
            print(customer.display_details())

    def display_all_accounts(self) -> None:
        for account in self._accounts.values():
            print(account.display_details())

    def apply_all_interest(self) -> None:
        for account in self._accounts.values():
            if isinstance(account, SavingsAccount):
                account.apply_interest()
        self._save_data()

def main():
    bank = Bank()
    
    while True:
        print("\n=== Banking System Menu ===")
        print("1. Add Customer")
        print("2. Create Account")
        print("3. Deposit")
        print("4. Withdraw")
        print("5. Transfer")
        print("6. View Customer Accounts")
        print("7. Apply Interest")
        print("8. Display All Customers")
        print("9. Display All Accounts")
        print("10. Exit")
        
        choice = input("\nEnter your choice (1-10): ")
        
        try:
            if choice == '1':
                customer_id = input("Enter customer ID: ")
                name = input("Enter customer name: ")
                address = input("Enter customer address: ")
                customer = Customer(customer_id, name, address)
                if bank.add_customer(customer):
                    print("Customer added successfully!")
                else:
                    print("Customer ID already exists!")

            elif choice == '2':
                customer_id = input("Enter customer ID: ")
                account_type = input("Enter account type (savings/checking): ")
                initial_balance = float(input("Enter initial balance: "))
                
                if account_type.lower() == 'savings':
                    interest_rate = float(input("Enter interest rate (e.g., 0.01 for 1%): "))
                    account = bank.create_account(customer_id, account_type, initial_balance, interest_rate=interest_rate)
                else:
                    overdraft_limit = float(input("Enter overdraft limit: "))
                    account = bank.create_account(customer_id, account_type, initial_balance, overdraft_limit=overdraft_limit)
                
                if account:
                    print(f"Account created successfully! Account number: {account.account_number}")
                else:
                    print("Failed to create account!")

            elif choice == '3':
                account_number = input("Enter account number: ")
                amount = float(input("Enter amount to deposit: "))
                if bank.deposit(account_number, amount):
                    print("Deposit successful!")
                else:
                    print("Deposit failed!")

            elif choice == '4':
                account_number = input("Enter account number: ")
                amount = float(input("Enter amount to withdraw: "))
                if bank.withdraw(account_number, amount):
                    print("Withdrawal successful!")
                else:
                    print("Withdrawal failed!")

            elif choice == '5':
                from_acc = input("Enter source account number: ")
                to_acc = input("Enter destination account number: ")
                amount = float(input("Enter amount to transfer: "))
                if bank.transfer_funds(from_acc, to_acc, amount):
                    print("Transfer successful!")
                else:
                    print("Transfer failed!")

            elif choice == '6':
                customer_id = input("Enter customer ID: ")
                accounts = bank.get_customer_accounts(customer_id)
                if accounts:
                    print("\nCustomer Accounts:")
                    for account in accounts:
                        print(account.display_details())
                else:
                    print("No accounts found for this customer!")

            elif choice == '7':
                bank.apply_all_interest()
                print("Interest applied to all savings accounts!")

            elif choice == '8':
                print("\nAll Customers:")
                bank.display_all_customers()

            elif choice == '9':
                print("\nAll Accounts:")
                bank.display_all_accounts()

            elif choice == '10':
                print("Thank you for using the Banking System!")
                break

            else:
                print("Invalid choice! Please try again.")

        except ValueError as e:
            print(f"Error: Invalid input! {str(e)}")
        except Exception as e:
            print(f"An error occurred: {str(e)}")

if __name__ == "__main__":
    main()