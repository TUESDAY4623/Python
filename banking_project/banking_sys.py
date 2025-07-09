#banking system
import pymongo
import random
# Connect to MongoDB (local)
client = pymongo.MongoClient("mongodb://localhost:27017/")

# Access database and collection
db = client['account']
collection = db['Bank Business Account']
collection = db['Bank Saving Account']

def verify_password(acc_no, account_type):
    if account_type == 'S' or account_type == 's':
        collection = db['Bank Saving Account']
    elif account_type == 'B' or account_type == 'b':
        collection = db['Bank Business Account']
    else:
        print("Invalid account type!")
        return False
    
    pwd = int(input("Enter your password: "))
    # Check both account number and password
    account = collection.find_one({"Account Number": acc_no, "Password": pwd})
    if account:
        return True
    else:
        print("Invalid password!")
        return False


def acc_hol(acc):
    p = input("what type of account you want to\nSaving Account(S)\nBusiness Account(B)\n>>>")
    if p == 'B'or p == 'b':
        collection = db['Bank Business Account']
        name = input("Enter the account holder name: ")
        age = int(input("Enter the age of account holder: "))
        gen = input("Male(M) or Female(F): ")
        dob = input("ENter the Account holder Date of Birth: ")
        phone = int(input("Enter the phone number of Account holder: "))
        email = input("Enter the email-Id of Account holder: ")
        bal = float(input("Enter the account holder balance deposited: "))
        add = input("Enter the account holder address: ")
        acc_no = random.randint(10**15, 10**16-1)
        Password = int(input("Enter atleast 6-digit password for your safety: "))
        collection.insert_one({
            "Name": name,
            "Age": age,
            "Gender": gen,
            "DOB": dob,
            "Phone_Number": phone,
            "Email_Id": email,
            "Balance": bal,
            "Address": add,
            "Account Number": acc_no,
            "Password": Password
        })
    if p == 'S'or p == 's':
        collection = db['Bank Saving Account']
        name = input("Enter the account holder name: ")
        age = int(input("Enter the age of account holder: "))
        gen = input("Male(M) or Female(F): ")
        dob = input("ENter the Account holder Date of Birth: ")
        phone = int(input("Enter the phone number of Account holder: "))
        email = input("Enter the email-Id of Account holder: ")
        bal = float(input("Enter the account holder balance deposited: "))
        add = input("Enter the account holder address: ")
        acc_no = random.randint(10**15, 10**16-1)
        Password = int(input("Enter atleast 6-digit password for your safety: "))
        collection.insert_one({
            "Name": name,
            "Age": age,
            "Gender": gen,
            "DOB": dob,
            "Phone_Number": phone,
            "Email_Id": email,
            "Balance": bal,
            "Address": add,
            "Account Number": acc_no,
            "Password": Password
        })
    else:
        print("Invalid input")
    
    print("Your account number is ",acc_no)
    print("Account open Successfully!")
    print("more Account want to add")
    y = input("Y/N: ")
    if y == 'Y' or y == 'y':
        acc_hol(acc)
    else:
        pass


def display(acc):
    t = input("What type of account do you have Business(B) or Saving(S)\n>>>")
    if t == 'S' or t == 's':
        collection = db['Bank Saving Account']
        x = int(input("Enter Account Number: "))
        if verify_password(x, t):
            results = list(collection.find({"Account Number": x}))
            if results:
                for doc in results:
                    for key, value in doc.items():
                        if key != "_id" and key != "Password":  # Don't show password
                            print(f"{key}: {value}")
    elif t == 'B' or t == 'b':
        collection = db['Bank Business Account']
        x = int(input("Enter Account Number: "))
        if verify_password(x, t):
            results = list(collection.find({"Account Number": x}))
            if results:
                for doc in results:
                    for key, value in doc.items():
                        if key != "_id" and key != "Password":  # Don't show password
                            print(f"{key}: {value}")
    else:
        print("Invalid account type!")


def loan(acc):
    db = client['account']
    collection_loan = db['Loan Account']
    collection_bank = db['Bank Busniess Account']
    collection_bank = db['Bank Saving Account']
    acc_no = int(input("Enter the Account Number: "))
    # Try to fetch account details from Bank Account
    account = collection_bank.find_one({"Account Number": acc_no})
    if account:
        print("Account found! Details will be fetched automatically.")
        name = account["Name"]
        age = account["Age"]
        gen = account["Gender"]
        dob = account["DOB"]
        phone = account["Phone_Number"]
        email = account["Email_Id"]
        bal = account["Balance"]
        add = account["Address"]
    else:
        print("Account not found! Please enter all details.")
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
    collection_loan.insert_one({
        "Name": name,
        "Age": age,
        "Gender": gen,
        "DOB": dob,
        "Phone_Number": phone,
        "Email_Id": email,
        "Balance": bal,
        "Address": add,
        "Account Number": acc_no,
        "Loan Account Number": loan_acc_no,
        "Loan Amount": loan,
        "Loan Time": time
    })
    print("Your account number is ", acc_no)
    print("Your loan account number is", loan_acc_no)
    print("Loan Account open Successfully!")
    print("More Loan Account want to add?")
    y = input("Y/N: ")
    if y == 'Y' or y == 'y':
        loan(acc)


def display_loan(acc):
    collection = db['Loan Account']
    x = int(input("Enter Loan Account Number or Account Number: "))
    results = list(collection.find({"Loan Account Number": x}))
    if results:
        for doc in results:
            for key, value in doc.items():
                if key != "_id":
                    print(f"{key}: {value}")
    results = list(collection.find({"Account Number": x}))
    if results:
        for doc in results:
            for key, value in doc.items():
                if key != "_id":
                    print(f"{key}: {value}")
    if results:
        for doc in results:
            for key, value in doc.items():
                if key == "_id":
                    print("Account not found!")


def edit(acc):
    a = input("what type of account do you have:\nBank Saving Account(S)\nBank Business Account(B)\nloan account(L)\n>>>")
    if a == 'L' or a == 'l':
        x = int(input("Enter the Loan account Number: "))
        collection = db['Loan Account']
        if collection.find_one({"Loan Account Number": x}):
            print("What do you want to edit?")
            print("1. Name")
            print("2. Age")
            print("3. Gender")
            print("4. Date of Birth")
            print("5. Phone Number")
            print("6. Email")
            print("7. Address")
            print("8. Loan Amount")
            print("9. Loan Time")
            choice = input("Choose your option>>> ")
            if choice == '1':
                new_name = input("Enter new name: ")
                collection.update_one({"Loan Account Number": x}, {"$set": {"Name": new_name}})
                print("Name has been changed!")
            elif choice == '2':
                new_age = int(input("Enter new age: "))
                collection.update_one({"Loan Account Number": x}, {"$set": {"Age": new_age}})
                print("Age has been changed!")
            elif choice == '3':
                new_gen = input("Enter new gender (M/F): ")
                collection.update_one({"Loan Account Number": x}, {"$set": {"Gender": new_gen}})
                print("Gender has been changed!")
            elif choice == '4':
                new_dob = input("Enter new date of birth: ")
                collection.update_one({"Loan Account Number": x}, {"$set": {"DOB": new_dob}})
                print("Date of Birth has been changed!")
            elif choice == '5':
                new_phone = int(input("Enter new phone number: "))
                collection.update_one({"Loan Account Number": x}, {"$set": {"Phone_Number": new_phone}})
                print("Phone Number has been changed!")
            elif choice == '6':
                new_email = input("Enter new email: ")
                collection.update_one({"Loan Account Number": x}, {"$set": {"Email_Id": new_email}})
                print("Email has been changed!")
            elif choice == '7':
                new_add = input("Enter new address: ")
                collection.update_one({"Loan Account Number": x}, {"$set": {"Address": new_add}})
                print("Address has been changed!")
            elif choice == '8':
                new_loan = int(input("Enter new loan amount: "))
                collection.update_one({"Loan Account Number": x}, {"$set": {"Loan Amount": new_loan}})
                print("Loan Amount has been changed!")
            elif choice == '9':
                new_time = int(input("Enter new loan time: "))
                collection.update_one({"Loan Account Number": x}, {"$set": {"Loan Time": new_time}})
                print("Loan Time has been changed!")
            else:
                print("Invalid input")
        else:
            print("Account not found!")


    elif a == 'S' or a == 's':
        x = int(input("Enter the bank account Number: "))
        collection = db['Bank Saving Account']
        if collection.find_one({"Account Number": x}):
            print("What do you want to edit?")
            print("1. Name")
            print("2. Age")
            print("3. Gender")
            print("4. Date of Birth")
            print("5. Phone Number")
            print("6. Email")
            print("7. Address")
            print("8. Balance")
            print("9. Password")
            choice = input("Choose your option>>> ")
            if choice == '1':
                if verify_password(x, a):
                    new_name = input("Enter new name: ")
                    collection.update_one({"Account Number": x}, {"$set": {"Name": new_name}})
                    print("Name has been changed!")
            elif choice == '2':
                if verify_password(x, a):
                    new_age = int(input("Enter new age: "))
                    collection.update_one({"Account Number": x}, {"$set": {"Age": new_age}})
                    print("Age has been changed!")
            elif choice == '3':
                if verify_password(x, a):
                    new_gen = input("Enter new gender (M/F): ")
                    collection.update_one({"Account Number": x}, {"$set": {"Gender": new_gen}})
                    print("Gender has been changed!")
            elif choice == '4':
                if verify_password(x, a):
                    new_dob = input("Enter new date of birth: ")
                    collection.update_one({"Account Number": x}, {"$set": {"DOB": new_dob}})
                    print("Date of Birth has been changed!")
            elif choice == '5':
                if verify_password(x, a):
                    new_phone = int(input("Enter new phone number: "))
                    collection.update_one({"Account Number": x}, {"$set": {"Phone_Number": new_phone}})
                    print("Phone Number has been changed!")
            elif choice == '6':
                if verify_password(x, a):
                    new_email = input("Enter new email: ")
                    collection.update_one({"Account Number": x}, {"$set": {"Email_Id": new_email}})
                    print("Email has been changed!")
            elif choice == '7':
                if verify_password(x, a):
                    new_add = input("Enter new address: ")
                    collection.update_one({"Account Number": x}, {"$set": {"Address": new_add}})
                    print("Address has been changed!")
            elif choice == '8':
                if verify_password(x, a):
                    new_bal = float(input("Enter new balance: "))
                    collection.update_one({"Account Number": x}, {"$set": {"Balance": new_bal}})
                    print("Balance has been changed!")
            elif choice == '9':
                if verify_password(x, a):
                    new_pass = int(input("Enter new password"))
                    collection.update_one({"Account Number": x}, {"$set": {"Password": new_pass}})
                    print("Password has been changed!")
            else:
                print("Invalid input")
        else:
            print("Account not found!")


    elif a == 'B' or a == 'b':
        x = int(input("Enter the bank account Number: "))
        collection = db['Bank Business Account']
        if collection.find_one({"Account Number": x}):
            print("What do you want to edit?")
            print("1. Name")
            print("2. Age")
            print("3. Gender")
            print("4. Date of Birth")
            print("5. Phone Number")
            print("6. Email")
            print("7. Address")
            print("8. Balance")
            choice = input("Choose your option>>> ")
            if choice == '1':
                if verify_password(x, a):
                    new_name = input("Enter new name: ")
                    collection.update_one({"Account Number": x}, {"$set": {"Name": new_name}})
                    print("Name has been changed!")
            elif choice == '2':
                if verify_password(x, a):
                    new_age = int(input("Enter new age: "))
                    collection.update_one({"Account Number": x}, {"$set": {"Age": new_age}})
                    print("Age has been changed!")
            elif     choice == '3':
                if verify_password(x, a):
                    new_gen = input("Enter new gender (M/F): ")
                    collection.update_one({"Account Number": x}, {"$set": {"Gender": new_gen}})
                    print("Gender has been changed!")
            elif choice == '4':
                if verify_password(x, a):
                    new_dob = input("Enter new date of birth: ")
                    collection.update_one({"Account Number": x}, {"$set": {"DOB": new_dob}})
                    print("Date of Birth has been changed!")
            elif choice == '5':
                if verify_password(x, a):
                    new_phone = int(input("Enter new phone number: "))
                    collection.update_one({"Account Number": x}, {"$set": {"Phone_Number": new_phone}})
                    print("Phone Number has been changed!")
            elif choice == '6':
                if verify_password(x, a):
                    new_email = input("Enter new email: ")
                    collection.update_one({"Account Number": x}, {"$set": {"Email_Id": new_email}})
                    print("Email has been changed!")
            elif choice == '7':
                if verify_password(x, a):
                    new_add = input("Enter new address: ")
                    collection.update_one({"Account Number": x}, {"$set": {"Address": new_add}})
                    print("Address has been changed!")
            elif choice == '8':
                if verify_password(x, a):
                    new_bal = float(input("Enter new balance: "))
                    collection.update_one({"Account Number": x}, {"$set": {"Balance": new_bal}})
                    print("Balance has been changed!")
            elif choice == '9':
                if verify_password(x, a):
                    new_pass = int(input("Enter new password"))
                    collection.update_one({"Account Number": x}, {"$set": {"Password": new_pass}})
                    print("Password has been changed!")
            else:
                print("Invalid input")
        else:
            print("Account not found!")
    else:
        print("Invalid input try again later")


def delete(acc):
    a = input("what type of account you want to delete\nBank Saving Account(S)\nBank Business Account(B)\nloan account(L)\n>>>")
    if a == 'L' or a == 'l':
        x = int(input("Enter the Loan account Number: "))
        collection = db['Loan Account']
        if collection.find_one({"Loan Account Number": x}):
            collection.delete_one({"Loan Account Number": x})
            print("Deletion process successful!!!")
        else:
            print("Account doesn't exists")
    elif a == 'B' or a == 'b':
        x = int(input("Enter the bank account Number: "))
        collection = db['Bank Business Account']
        if collection.find_one({"Account Number": x}):
            collection.delete_one({"Account Number": x})
            print("Deletion process successful!!!")
        else:
            print("Account doesn't exists")
    elif a == 'S' or a == 's':
        x = int(input("Enter the bank account Number: "))
        collection = db['Bank Saving Account']
        if collection.find_one({"Account Number": x}):
            collection.delete_one({"Account Number": x})
            print("Deletion process successful!!!")
        else:
            print("Account doesn't exists")
    else:
        print("Invalid input")


def main():
    acc=[]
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
            acc_hol(acc)
        elif choice == '2':
            display(acc)
        elif choice == '3':
            loan(acc)
        elif choice == '4':
            display_loan(acc)
        elif choice == '5':
            edit(acc)
        elif choice == '6':
            delete(acc)
        elif choice == '7':
            print("Exiting.....")
            break
        else:
            print("Invalid input")

if __name__ == "__main__":
    main()


