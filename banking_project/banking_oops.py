import random
class BankAccount:
    def __init__(self, name, age, gender, dob, phone, email, balance, address, acc_no, password):
        self.name = name
        self.age = age
        self.gender = gender
        self.dob = dob
        self.phone = phone
        self.email = email
        self.balance = balance
        self.address = address
        self.acc_no = acc_no
        self.password = password

    def display(self):
        print(f"Name: {self.name}\nAge: {self.age}\nGender: {self.gender}\nDOB: {self.dob}\nPhone: {self.phone}\nEmail: {self.email}\nBalance: {self.balance}\nAddress: {self.address}\nAccount Number: {self.acc_no}")

class LoanAccount(BankAccount):
    def __init__(self, name, age, gender, dob, phone, email, balance, address, acc_no, loan_acc_no, loan, time, password):
        super().__init__(name, age, gender, dob, phone, email, balance, address, acc_no, password)
        self.loan_acc_no = loan_acc_no
        self.loan = loan
        self.time = time

    def display(self):
        super().display()
        print(f"Loan Account Number: {self.loan_acc_no}\nLoan Amount: {self.loan}\nLoan Time: {self.time}")

class Bank:
    def __init__(self):
        self.accounts = []

    def add_account(self, account):
        self.accounts.append(account)

    def display_account(self, acc_no, account_type):
        for account in self.accounts:
            if account.acc_no == acc_no and account.password == password:
                account.display()
                return
        else:
            print("Account not found or password is incorrect!")

    def delete_account(self, acc_no, account_type):
        for account in self.accounts:
            if account.acc_no == acc_no and account.password == password:
                self.accounts.remove(account)
                print("Deletion process successful!!!")
                return
        else:
            print("Account not found or password is incorrect!")

    def edit_account(self, acc_no, account_type, new_name, new_age, new_gen, new_dob, new_phone, new_email, new_bal, new_pass):
        for account in self.accounts:
            if account.acc_no == acc_no and account.password == password:
                account.name = new_name
                account.age = new_age
                account.gender = new_gen
                account.dob = new_dob
                account.phone = new_phone
                account.email = new_email
                account.balance = new_bal
                account.password = new_pass
                print("Account details have been updated!")
                return
        else:
            print("Account not found or password is incorrect!")

def main():
    bank = Bank()
    while True:
        print("\nWelcome to your Bank")
        print("1. Add Bank Account")
        print("2. Display Account")
        print("3. Add Loan Account")
        print("4. Display Loan Account")
        print("5. Change in existing Account")
        print("6. Delete Existing Account")
        print("7. Exit")
        choice = input("Choose an option: ")

        if choice == '1':
            p = input("what type of account you want to\nSaving Account(S)\nBusiness Account(B)\n>>>")
            name = input("Enter the account holder name: ")
            age = int(input("Enter the age of account holder: "))
            gen = input("Male(M) or Female(F): ")
            dob = input("ENter the Account holder Date of Birth: ")
            phone = int(input("Enter the phone number of Account holder: "))
            email = input("Enter the email-Id of Account holder: ")
            bal = float(input("Enter the account holder balance deposited: "))
            add = input("Enter the account holder address: ")
            acc_no = random.randint(10**15, 10**16-1)
            password = int(input("Enter atleast 6-digit password for your safety: "))
            account = BankAccount(name, age, gen, dob, phone, email, bal, add, acc_no, password)
            bank.add_account(account)
        elif choice == '2':
            acc_no = int(input("Enter Account Number: "))
            account_type = input("Enter the account type: ")
            bank.display_account(acc_no, account_type)
        elif choice == '3':
            acc_no = int(input("Enter the Account Number: "))
            name = input("Enter the account holder name: ")
            age = int(input("Enter the age of account holder: "))
            gen = input("Male(M) or Female(F): ")
            dob = input("ENter the Account holder Date of Birth:")
            phone = int(input("Enter the phone number of Account holder:"))
            email = input("Enter the email-Id of Account holder:")
            bal = float(input("Enter the account holder balance deposited: "))
            add = input("Enter the account holder address: ")
            loan = int(input("ENter the amount of loan issued: "))
            time = int(input("For how much year it issued for: "))
            loan_acc_no = random.randint(10**15, 10**16-1)
            password = int(input("Enter atleast 6-digit password for your safety: "))
            loan_account = LoanAccount(name, age, gen, dob, phone, email, bal, add, acc_no, loan_acc_no, loan, time, password)
            bank.add_account(loan_account)
        elif choice == '4':
            acc_no = int(input("Enter Loan Account Number or Account Number: "))
            account_type = input("Enter the account type: ")
            bank.display_account(acc_no, account_type)
        elif choice == '5':
            acc_no = int(input("Enter the Account Number: "))
            account_type = input("Enter the account type: ")
            new_name = input("Enter new name: ")
            new_age = int(input("Enter new age: "))
            new_gen = input("Enter new gender (M/F): ")
            new_dob = input("Enter new date of birth: ")
            new_phone = int(input("Enter new phone number: "))
            new_email = input("Enter new email: ")
            new_bal = float(input("Enter new balance: "))
            new_pass = int(input("Enter new password"))
            bank.edit_account(acc_no, account_type, new_name, new_age, new_gen, new_dob, new_phone, new_email, new_bal, new_pass)
        elif choice == '6':
            acc_no = int(input("Enter the Account Number: "))
            account_type = input("Enter the account type: ")
            bank.delete_account(acc_no, account_type)
        elif choice == '7':
            print("Exiting.....")
            break
        else:
            print("Invalid input")

if __name__ == "__main__":
    main()


