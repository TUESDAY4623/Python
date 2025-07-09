# import pymongo

# # Connect to MongoDB (local)
# client = pymongo.MongoClient("mongodb://localhost:27017/")

# # Access database and collection
# db = client['test_database']
# collection = db['test_collection']

# # Insert a document
# collection.insert_one({"name": "Alice", "age": 30})

# # Retrieve and print all documents
# for doc in collection.find():
#     print(doc)


#     a = input("Enter the type of Account you want to delete\nLoan Account(L)\nBank Account(B)\n>>>")
#     if a == 'L' or a == 'l':
#         db = client['account']
#         collection = db['Loan Account']
#         x = input("Enter the Loan account Number: ")
#         results = list(collection.find({"Loan Account Number": x}))
#         if results:
#             for doc in results:
#                 for key, value in doc.items():
#                     if key != "_id":
#                         print(f"{key}: {value}")
#         con = input("Do you want to delete this account? (Y/N)")
#         if con =='Y' or con == 'y':
#             collection.delete_one({"Loan Account Number": x})
#             print("account deletion successful")
#     elif a == 'B' or a == 'b':
#         db = client['account']
#         collection = db['Bank Account']
#         x = input("Enter the bank account Number: ")
#         results = list(collection.find({"Account Number": x}))
#         if results:
#             for doc in results:
#                 for key, value in doc.items():
#                     if key != "_id":
#                         print(f"{key}: {value}")
#             con = input("Do you want to delete this account? (Y/N)")
#             if con =='Y' or con == 'y':
#                 collection.delete_one({"Account Number": x})
#                 print("account deletion successful")
#         else:
#             print("invalid")
#     else:
#         print("Invalid input")


# #banking system
# import pymongo
# import random
# # Connect to MongoDB (local)
# client = pymongo.MongoClient("mongodb://localhost:27017/")

# # Access database and collection
# db = client['account']
# collection = db['Bank Business Account']
# collection = db['Bank Saving Account']

# def acc_hol(acc):
#     p = input("what type of account you want to\nSaving Account(S)\nBusiness Account(B)\n>>>")
#     if p == 'B'or p == 'b':
#         collection = db['Bank Business Account']
#         name = input("Enter the account holder name: ")
#         age = int(input("Enter the age of account holder: "))
#         gen = input("Male(M) or Female(F): ")
#         dob = input("ENter the Account holder Date of Birth: ")
#         phone = int(input("Enter the phone number of Account holder: "))
#         email = input("Enter the email-Id of Account holder: ")
#         bal = float(input("Enter the account holder balance deposited: "))
#         add = input("Enter the account holder address: ")
#         acc_no = random.randint(10**15, 10**16-1)
#         collection.insert_one({
#             "Name": name,
#             "Age": age,
#             "Gender": gen,
#             "DOB": dob,
#             "Phone_Number": phone,
#             "Email_Id": email,
#             "Balance": bal,
#             "Address": add,
#             "Account Number": acc_no
#         })
#     if p == 'S'or p == 's':
#         collection = db['Bank Saving Account']
#         name = input("Enter the account holder name: ")
#         age = int(input("Enter the age of account holder: "))
#         gen = input("Male(M) or Female(F): ")
#         dob = input("ENter the Account holder Date of Birth: ")
#         phone = int(input("Enter the phone number of Account holder: "))
#         email = input("Enter the email-Id of Account holder: ")
#         bal = float(input("Enter the account holder balance deposited: "))
#         add = input("Enter the account holder address: ")
#         acc_no = random.randint(10**15, 10**16-1)
#         collection.insert_one({
#             "Name": name,
#             "Age": age,
#             "Gender": gen,
#             "DOB": dob,
#             "Phone_Number": phone,
#             "Email_Id": email,
#             "Balance": bal,
#             "Address": add,
#             "Account Number": acc_no
#         })
#     else:
#         print("Invalid input")
#     print("Your account number is ",acc_no)
#     print("Account open Successfully!")
#     print("more Account want to add")
#     y = input("Y/N: ")

#     if y != 'N' or y != 'n':
#         acc_hol(acc)

# def display(acc):
#     x = int(input("Enter Account Number: "))
#     results = list(collection.find({"Account Number": x}))
#     if results:
#         for doc in results:
#             for key, value in doc.items():
#                 if key != "_id":
#                     print(f"{key}: {value}")
#     else:
#         print("Account not found!")

# def loan(acc):
#     db = client['account']
#     collection_loan = db['Loan Account']
#     collection_bank = db['Bank Busniess Account']
#     collection_bank = db['Bank Saving Account']
#     acc_no = int(input("Enter the Account Number: "))
#     # Try to fetch account details from Bank Account
#     account = collection_bank.find_one({"Account Number": acc_no})
#     if account:
#         print("Account found! Details will be fetched automatically.")
#         name = account["Name"]
#         age = account["Age"]
#         gen = account["Gender"]
#         dob = account["DOB"]
#         phone = account["Phone_Number"]
#         email = account["Email_Id"]
#         bal = account["Balance"]
#         add = account["Address"]
#     else:
#         print("Account not found! Please enter all details.")
#         name = input("Enter the account holder name: ")
#         age = int(input("Enter the age of account holder: "))
#         gen = input("Male(M) or Female(F): ")
#         dob = input("ENter the Account holder Date of Birth:")
#         phone = int(input("Enter the phone number of Account holder:"))
#         email = input("Enter the email-Id of Account holder:")
#         bal = float(input("Enter the account holder balance deposited: "))
#         add = input("Enter the account holder address: ")
#     loan = int(input("ENter the amount of loan issued: "))
#     time = int(input("For how much year it issued for: "))
#     loan_acc_no = random.randint(10**15, 10**16-1)
#     collection_loan.insert_one({
#         "Name": name,
#         "Age": age,
#         "Gender": gen,
#         "DOB": dob,
#         "Phone_Number": phone,
#         "Email_Id": email,
#         "Balance": bal,
#         "Address": add,
#         "Account Number": acc_no,
#         "Loan Account Number": loan_acc_no,
#         "Loan Amount": loan,
#         "Loan Time": time
#     })
#     print("Your account number is ", acc_no)
#     print("Your loan account number is", loan_acc_no)
#     print("Loan Account open Successfully!")
#     print("More Loan Account want to add?")
#     y = input("Y/N: ")
#     if y != 'N' or y == 'n':
#         loan(acc)

# def display_loan(acc):
#     collection = db['Loan Account']
#     x = int(input("Enter Loan Account Number or Account Number: "))
#     results = list(collection.find({"Loan Account Number": x}))
#     if results:
#         for doc in results:
#             for key, value in doc.items():
#                 if key != "_id":
#                     print(f"{key}: {value}")

#     results = list(collection.find({"Account Number": x}))
#     if results:
#         for doc in results:
#             for key, value in doc.items():
#                 if key != "_id":
#                     print(f"{key}: {value}")

#     else:
#         print("Account not found!")

# def edit(acc):
#     a = input("what type of account do you have:\nBank Saving Account(S)\nBank Business Account(B)\nloan account(L)\n>>>")
#     if a == 'L' or a == 'l':
#         pass
#     elif a == 'S' or a == 's':
#         pass
#     elif a == 'B' or a == 'b':
#         pass
#     else:
#         print("Invalid input try again later")

# def delete(acc):
#     a = input("what type of account you want to delete\nBank Saving Account(S)\nBank Business Account(B)\nloan account(L)\n>>>")
#     if a == 'L' or a == 'l':
#         x = int(input("Enter the Loan account Number: "))
#         collection = db['Loan Account']
#         if collection.find_one({"Loan Account Number": x}):
#             collection.delete_one({"Loan Account Number": x})
#             print("Deletion process successful!!!")
#         else:
#             print("Account doesn't exists")
#     elif a == 'B' or a == 'b':
#         x = int(input("Enter the bank account Number: "))
#         collection = db['Bank Business Account']
#         if collection.find_one({"Account Number": x}):
#             collection.delete_one({"Account Number": x})
#             print("Deletion process successful!!!")
#         else:
#             print("Account doesn't exists")
#     elif a == 'S' or a == 's':
#         x = int(input("Enter the bank account Number: "))
#         collection = db['Bank Saving Account']
#         if collection.find_one({"Account Number": x}):
#             collection.delete_one({"Account Number": x})
#             print("Deletion process successful!!!")
#         else:
#             print("Account doesn't exists")
#     else:
#         print("Invalid input")

# def main():
#     acc=[]
#     while True:
#         print("\nWelcome to your Bank")
#         print("1. Add Bank Account")
#         print("2. Display Account")
#         print("3. Add Loan Account")
#         print("4. Display Loan Account")
#         print("5. Change in existing Account")
#         print("6. Delete Existing Account")
#         print("7. Exit")
#         choice = input("Choose an option: ")

#         if choice == '1':
#             acc_hol(acc)
#         elif choice == '2':
#             display(acc)
#         elif choice == '3':
#             loan(acc)
#         elif choice == '4':
#             display_loan(acc)
#         elif choice == '5':
#             edit(acc)
#         elif choice == '6':
#             delete(acc)
#         elif choice == '7':
#             print("Exiting.....")
#             break
#         else:
#             print("Invalid input")

# if __name__ == "__main__":
#     main()



# #banking system
# import pymongo
# import random
# # Connect to MongoDB (local)
# client = pymongo.MongoClient("mongodb://localhost:27017/")

# # Access database and collection
# db = client['account']
# collection = db['Bank Business Account']
# collection = db['Bank Saving Account']

# def verify_password(acc_no, account_type):
#     if account_type == 'S' or account_type == 's':
#         collection = db['Bank Saving Account']
#     elif account_type == 'B' or account_type == 'b':
#         collection = db['Bank Business Account']
#     else:
#         print("Invalid account type!")
#         return False
    
#     pwd = int(input("Enter your password: "))
#     # Check both account number and password
#     account = collection.find_one({"Account Number": acc_no, "Password": pwd})
#     if account:
#         return True
#     else:
#         print("Invalid password!")
#         return False

# def acc_hol(acc):
#     p = input("what type of account you want to\nSaving Account(S)\nBusiness Account(B)\n>>>")
#     if p == 'B'or p == 'b':
#         collection = db['Bank Business Account']
#         name = input("Enter the account holder name: ")
#         age = int(input("Enter the age of account holder: "))
#         gen = input("Male(M) or Female(F): ")
#         dob = input("ENter the Account holder Date of Birth: ")
#         phone = int(input("Enter the phone number of Account holder: "))
#         email = input("Enter the email-Id of Account holder: ")
#         bal = float(input("Enter the account holder balance deposited: "))
#         add = input("Enter the account holder address: ")
#         acc_no = random.randint(10**15, 10**16-1)
#         Password = int(input("Enter atleast 6-digit password for your safety: "))
#         collection.insert_one({
#             "Name": name,
#             "Age": age,
#             "Gender": gen,
#             "DOB": dob,
#             "Phone_Number": phone,
#             "Email_Id": email,
#             "Balance": bal,
#             "Address": add,
#             "Account Number": acc_no,
#             "Password": Password
#         })
#     if p == 'S'or p == 's':
#         collection = db['Bank Saving Account']
#         name = input("Enter the account holder name: ")
#         age = int(input("Enter the age of account holder: "))
#         gen = input("Male(M) or Female(F): ")
#         dob = input("ENter the Account holder Date of Birth: ")
#         phone = int(input("Enter the phone number of Account holder: "))
#         email = input("Enter the email-Id of Account holder: ")
#         bal = float(input("Enter the account holder balance deposited: "))
#         add = input("Enter the account holder address: ")
#         acc_no = random.randint(10**15, 10**16-1)
#         Password = int(input("Enter atleast 6-digit password for your safety: "))
#         collection.insert_one({
#             "Name": name,
#             "Age": age,
#             "Gender": gen,
#             "DOB": dob,
#             "Phone_Number": phone,
#             "Email_Id": email,
#             "Balance": bal,
#             "Address": add,
#             "Account Number": acc_no,
#             "Password": Password
#         })
#     else:
#         print("Invalid input")
    
#     print("Your account number is ",acc_no)
#     print("Account open Successfully!")
#     print("more Account want to add")
#     y = input("Y/N: ")
#     if y == 'Y' or y == 'y':
#         acc_hol(acc)
#     else:
#         pass



# def display(acc):
#     t = input("What type of account do you have Business(B) or Saving(S)\n>>>")
#     if t == 'S' or t == 's':
#         collection = db['Bank Saving Account']
#         x = int(input("Enter Account Number: "))
#         if verify_password(x, t):
#             results = list(collection.find({"Account Number": x}))
#             if results:
#                 for doc in results:
#                     for key, value in doc.items():
#                         if key != "_id" and key != "Password":  # Don't show password
#                             print(f"{key}: {value}")
#     elif t == 'B' or t == 'b':
#         collection = db['Bank Business Account']
#         x = int(input("Enter Account Number: "))
#         if verify_password(x, t):
#             results = list(collection.find({"Account Number": x}))
#             if results:
#                 for doc in results:
#                     for key, value in doc.items():
#                         if key != "_id" and key != "Password":  # Don't show password
#                             print(f"{key}: {value}")
#     else:
#         print("Invalid account type!")



# def loan(acc):
#     db = client['account']
#     collection_loan = db['Loan Account']
#     collection_bank = db['Bank Busniess Account']
#     collection_bank = db['Bank Saving Account']
#     acc_no = int(input("Enter the Account Number: "))
#     # Try to fetch account details from Bank Account
#     account = collection_bank.find_one({"Account Number": acc_no})
#     if account:
#         print("Account found! Details will be fetched automatically.")
#         name = account["Name"]
#         age = account["Age"]
#         gen = account["Gender"]
#         dob = account["DOB"]
#         phone = account["Phone_Number"]
#         email = account["Email_Id"]
#         bal = account["Balance"]
#         add = account["Address"]
#     else:
#         print("Account not found! Please enter all details.")
#         name = input("Enter the account holder name: ")
#         age = int(input("Enter the age of account holder: "))
#         gen = input("Male(M) or Female(F): ")
#         dob = input("ENter the Account holder Date of Birth:")
#         phone = int(input("Enter the phone number of Account holder:"))
#         email = input("Enter the email-Id of Account holder:")
#         bal = float(input("Enter the account holder balance deposited: "))
#         add = input("Enter the account holder address: ")
#     loan = int(input("ENter the amount of loan issued: "))
#     time = int(input("For how much year it issued for: "))
#     loan_acc_no = random.randint(10**15, 10**16-1)
#     collection_loan.insert_one({
#         "Name": name,
#         "Age": age,
#         "Gender": gen,
#         "DOB": dob,
#         "Phone_Number": phone,
#         "Email_Id": email,
#         "Balance": bal,
#         "Address": add,
#         "Account Number": acc_no,
#         "Loan Account Number": loan_acc_no,
#         "Loan Amount": loan,
#         "Loan Time": time
#     })
#     print("Your account number is ", acc_no)
#     print("Your loan account number is", loan_acc_no)
#     print("Loan Account open Successfully!")
#     print("More Loan Account want to add?")
#     y = input("Y/N: ")
#     if y == 'Y' or y == 'y':
#         loan(acc)



# def display_loan(acc):
#     collection = db['Loan Account']
#     x = int(input("Enter Loan Account Number or Account Number: "))
#     results = list(collection.find({"Loan Account Number": x}))
#     if results:
#         for doc in results:
#             for key, value in doc.items():
#                 if key != "_id":
#                     print(f"{key}: {value}")
#     results = list(collection.find({"Account Number": x}))
#     if results:
#         for doc in results:
#             for key, value in doc.items():
#                 if key != "_id":
#                     print(f"{key}: {value}")
#     if results:
#         for doc in results:
#             for key, value in doc.items():
#                 if key == "_id":
#                     print("Account not found!")




# def edit(acc):
#     a = input("what type of account do you have:\nBank Saving Account(S)\nBank Business Account(B)\nloan account(L)\n>>>")
#     if a == 'L' or a == 'l':
#         x = int(input("Enter the Loan account Number: "))
#         collection = db['Loan Account']
#         if collection.find_one({"Loan Account Number": x}):
#             print("What do you want to edit?")
#             print("1. Name")
#             print("2. Age")
#             print("3. Gender")
#             print("4. Date of Birth")
#             print("5. Phone Number")
#             print("6. Email")
#             print("7. Address")
#             print("8. Loan Amount")
#             print("9. Loan Time")
#             choice = input("Choose your option>>> ")
#             if choice == '1':
#                 new_name = input("Enter new name: ")
#                 collection.update_one({"Loan Account Number": x}, {"$set": {"Name": new_name}})
#                 print("Name has been changed!")
#             elif choice == '2':
#                 new_age = int(input("Enter new age: "))
#                 collection.update_one({"Loan Account Number": x}, {"$set": {"Age": new_age}})
#                 print("Age has been changed!")
#             elif choice == '3':
#                 new_gen = input("Enter new gender (M/F): ")
#                 collection.update_one({"Loan Account Number": x}, {"$set": {"Gender": new_gen}})
#                 print("Gender has been changed!")
#             elif choice == '4':
#                 new_dob = input("Enter new date of birth: ")
#                 collection.update_one({"Loan Account Number": x}, {"$set": {"DOB": new_dob}})
#                 print("Date of Birth has been changed!")
#             elif choice == '5':
#                 new_phone = int(input("Enter new phone number: "))
#                 collection.update_one({"Loan Account Number": x}, {"$set": {"Phone_Number": new_phone}})
#                 print("Phone Number has been changed!")
#             elif choice == '6':
#                 new_email = input("Enter new email: ")
#                 collection.update_one({"Loan Account Number": x}, {"$set": {"Email_Id": new_email}})
#                 print("Email has been changed!")
#             elif choice == '7':
#                 new_add = input("Enter new address: ")
#                 collection.update_one({"Loan Account Number": x}, {"$set": {"Address": new_add}})
#                 print("Address has been changed!")
#             elif choice == '8':
#                 new_loan = int(input("Enter new loan amount: "))
#                 collection.update_one({"Loan Account Number": x}, {"$set": {"Loan Amount": new_loan}})
#                 print("Loan Amount has been changed!")
#             elif choice == '9':
#                 new_time = int(input("Enter new loan time: "))
#                 collection.update_one({"Loan Account Number": x}, {"$set": {"Loan Time": new_time}})
#                 print("Loan Time has been changed!")
#             else:
#                 print("Invalid input")
#         else:
#             print("Account not found!")


#     elif a == 'S' or a == 's':
#         x = int(input("Enter the bank account Number: "))
#         collection = db['Bank Saving Account']
#         if collection.find_one({"Account Number": x}):
#             print("What do you want to edit?")
#             print("1. Name")
#             print("2. Age")
#             print("3. Gender")
#             print("4. Date of Birth")
#             print("5. Phone Number")
#             print("6. Email")
#             print("7. Address")
#             print("8. Balance")
#             print("9. Password")
#             choice = input("Choose your option>>> ")
#             if choice == '1':
#                 new_name = input("Enter new name: ")
#                 collection.update_one({"Account Number": x}, {"$set": {"Name": new_name}})
#                 print("Name has been changed!")
#             elif choice == '2':
#                 new_age = int(input("Enter new age: "))
#                 collection.update_one({"Account Number": x}, {"$set": {"Age": new_age}})
#                 print("Age has been changed!")
#             elif choice == '3':
#                 new_gen = input("Enter new gender (M/F): ")
#                 collection.update_one({"Account Number": x}, {"$set": {"Gender": new_gen}})
#                 print("Gender has been changed!")
#             elif choice == '4':
#                 new_dob = input("Enter new date of birth: ")
#                 collection.update_one({"Account Number": x}, {"$set": {"DOB": new_dob}})
#                 print("Date of Birth has been changed!")
#             elif choice == '5':
#                 new_phone = int(input("Enter new phone number: "))
#                 collection.update_one({"Account Number": x}, {"$set": {"Phone_Number": new_phone}})
#                 print("Phone Number has been changed!")
#             elif choice == '6':
#                 new_email = input("Enter new email: ")
#                 collection.update_one({"Account Number": x}, {"$set": {"Email_Id": new_email}})
#                 print("Email has been changed!")
#             elif choice == '7':
#                 new_add = input("Enter new address: ")
#                 collection.update_one({"Account Number": x}, {"$set": {"Address": new_add}})
#                 print("Address has been changed!")
#             elif choice == '8':
#                 new_bal = float(input("Enter new balance: "))
#                 collection.update_one({"Account Number": x}, {"$set": {"Balance": new_bal}})
#                 print("Balance has been changed!")
#             elif choice == '9':
#                 if verify_password(x, a):
#                     new_pass = int(input("Enter new password"))
#                     collection.update_one({"Account Number": x}, {"$set": {"Password": new_pass}})
#                     print("Password has been changed!")
#             else:
#                 print("Invalid input")
#         else:
#             print("Account not found!")


#     elif a == 'B' or a == 'b':
#         x = int(input("Enter the bank account Number: "))
#         collection = db['Bank Business Account']
#         if collection.find_one({"Account Number": x}):
#             print("What do you want to edit?")
#             print("1. Name")
#             print("2. Age")
#             print("3. Gender")
#             print("4. Date of Birth")
#             print("5. Phone Number")
#             print("6. Email")
#             print("7. Address")
#             print("8. Balance")
#             choice = input("Choose your option>>> ")
#             if choice == '1':
#                 new_name = input("Enter new name: ")
#                 collection.update_one({"Account Number": x}, {"$set": {"Name": new_name}})
#                 print("Name has been changed!")
#             elif choice == '2':
#                 new_age = int(input("Enter new age: "))
#                 collection.update_one({"Account Number": x}, {"$set": {"Age": new_age}})
#                 print("Age has been changed!")
#             elif choice == '3':
#                 new_gen = input("Enter new gender (M/F): ")
#                 collection.update_one({"Account Number": x}, {"$set": {"Gender": new_gen}})
#                 print("Gender has been changed!")
#             elif choice == '4':
#                 new_dob = input("Enter new date of birth: ")
#                 collection.update_one({"Account Number": x}, {"$set": {"DOB": new_dob}})
#                 print("Date of Birth has been changed!")
#             elif choice == '5':
#                 new_phone = int(input("Enter new phone number: "))
#                 collection.update_one({"Account Number": x}, {"$set": {"Phone_Number": new_phone}})
#                 print("Phone Number has been changed!")
#             elif choice == '6':
#                 new_email = input("Enter new email: ")
#                 collection.update_one({"Account Number": x}, {"$set": {"Email_Id": new_email}})
#                 print("Email has been changed!")
#             elif choice == '7':
#                 new_add = input("Enter new address: ")
#                 collection.update_one({"Account Number": x}, {"$set": {"Address": new_add}})
#                 print("Address has been changed!")
#             elif choice == '8':
#                 new_bal = float(input("Enter new balance: "))
#                 collection.update_one({"Account Number": x}, {"$set": {"Balance": new_bal}})
#                 print("Balance has been changed!")
#             elif choice == '9':
#                 if verify_password(x, a):
#                     new_pass = int(input("Enter new password"))
#                     collection.update_one({"Account Number": x}, {"$set": {"Password": new_pass}})
#                     print("Password has been changed!")
#             else:
#                 print("Invalid input")
#         else:
#             print("Account not found!")
#     else:
#         print("Invalid input try again later")




# def delete(acc):
#     a = input("what type of account you want to delete\nBank Saving Account(S)\nBank Business Account(B)\nloan account(L)\n>>>")
#     if a == 'L' or a == 'l':
#         x = int(input("Enter the Loan account Number: "))
#         collection = db['Loan Account']
#         if collection.find_one({"Loan Account Number": x}):
#             collection.delete_one({"Loan Account Number": x})
#             print("Deletion process successful!!!")
#         else:
#             print("Account doesn't exists")
#     elif a == 'B' or a == 'b':
#         x = int(input("Enter the bank account Number: "))
#         collection = db['Bank Business Account']
#         if collection.find_one({"Account Number": x}):
#             collection.delete_one({"Account Number": x})
#             print("Deletion process successful!!!")
#         else:
#             print("Account doesn't exists")
#     elif a == 'S' or a == 's':
#         x = int(input("Enter the bank account Number: "))
#         collection = db['Bank Saving Account']
#         if collection.find_one({"Account Number": x}):
#             collection.delete_one({"Account Number": x})
#             print("Deletion process successful!!!")
#         else:
#             print("Account doesn't exists")
#     else:
#         print("Invalid input")



# def main():
#     acc=[]
#     while True:
#         print("\nWelcome to your Bank")
#         print("1. Add Bank Account")
#         print("2. Display Account")
#         print("3. Add Loan Account")
#         print("4. Display Loan Account")
#         print("5. Change in existing Account")
#         print("6. Delete Existing Account")
#         print("7. Exit")
#         choice = input("Choose an option: ")

#         if choice == '1':
#             acc_hol(acc)
#         elif choice == '2':
#             display(acc)
#         elif choice == '3':
#             loan(acc)
#         elif choice == '4':
#             display_loan(acc)
#         elif choice == '5':
#             edit(acc)
#         elif choice == '6':
#             delete(acc)
#         elif choice == '7':
#             print("Exiting.....")
#             break
#         else:
#             print("Invalid input")

# if __name__ == "__main__":
#     main()


#original code
# #banking system
# import pymongo
# import random
# # Connect to MongoDB (local)
# client = pymongo.MongoClient("mongodb://localhost:27017/")

# # Access database and collection
# db = client['account']
# collection = db['Bank Business Account']
# collection = db['Bank Saving Account']

# # def pass(acc):
# #     p = print("Enter the password ")
# def acc_hol(acc):
#     p = input("what type of account you want to\nSaving Account(S)\nBusiness Account(B)\n>>>")
#     if p == 'B'or p == 'b':
#         collection = db['Bank Business Account']
#         name = input("Enter the account holder name: ")
#         age = int(input("Enter the age of account holder: "))
#         gen = input("Male(M) or Female(F): ")
#         dob = input("ENter the Account holder Date of Birth: ")
#         phone = int(input("Enter the phone number of Account holder: "))
#         email = input("Enter the email-Id of Account holder: ")
#         bal = float(input("Enter the account holder balance deposited: "))
#         add = input("Enter the account holder address: ")
#         acc_no = random.randint(10**15, 10**16-1)
#         Password = int(input("Enter atleast 6-digit password for your safety"))
#         collection.insert_one({
#             "Name": name,
#             "Age": age,
#             "Gender": gen,
#             "DOB": dob,
#             "Phone_Number": phone,
#             "Email_Id": email,
#             "Balance": bal,
#             "Address": add,
#             "Account Number": acc_no,
#             "Password": Password
#         })
#     if p == 'S'or p == 's':
#         collection = db['Bank Saving Account']
#         name = input("Enter the account holder name: ")
#         age = int(input("Enter the age of account holder: "))
#         gen = input("Male(M) or Female(F): ")
#         dob = input("ENter the Account holder Date of Birth: ")
#         phone = int(input("Enter the phone number of Account holder: "))
#         email = input("Enter the email-Id of Account holder: ")
#         bal = float(input("Enter the account holder balance deposited: "))
#         add = input("Enter the account holder address: ")
#         acc_no = random.randint(10**15, 10**16-1)
#         Password = int(input("Enter atleast 6-digit password for your safety"))
#         collection.insert_one({
#             "Name": name,
#             "Age": age,
#             "Gender": gen,
#             "DOB": dob,
#             "Phone_Number": phone,
#             "Email_Id": email,
#             "Balance": bal,
#             "Address": add,
#             "Account Number": acc_no,
#             "Password": Password
#         })
#     else:
#         print("Invalid input")
#     print("Your account number is ",acc_no)
#     print("Account open Successfully!")
#     print("more Account want to add")
#     y = input("Y/N: ")

#     if y != 'N' or y != 'n':
#         acc_hol(acc)

# def display(acc):
#     t = input("What type of account do you have Business(B) or Saving(S): ")
#     if t == 'S' or t == 's':
#         collection = db['Bank Saving Account']
#         x = int(input("Enter Account Number: "))
#         pwd = int(input("Enter your password: "))
#         # Check both account number and password
#         results = list(collection.find({"Account Number": x, "Password": pwd}))
#         if results:
#             for doc in results:
#                 for key, value in doc.items():
#                     if key != "_id" and key != "Password":  # Don't show password
#                         print(f"{key}: {value}")
#         else:
#             print("Invalid Account Number or Password!")
#     elif t == 'B' or t == 'b':
#         collection = db['Bank Business Account']
#         x = int(input("Enter Account Number: "))
#         pwd = int(input("Enter your password: "))
#         # Check both account number and password
#         results = list(collection.find({"Account Number": x, "Password": pwd}))
#         if results:
#             for doc in results:
#                 for key, value in doc.items():
#                     if key != "_id" and key != "Password":  # Don't show password
#                         print(f"{key}: {value}")
#         else:
#             print("Invalid Account Number or Password!")
#     else:
#         print("Invalid account type selected!")

# def loan(acc):
#     db = client['account']
#     collection_loan = db['Loan Account']
#     collection_bank = db['Bank Busniess Account']
#     collection_bank = db['Bank Saving Account']
#     acc_no = int(input("Enter the Account Number: "))
#     # Try to fetch account details from Bank Account
#     account = collection_bank.find_one({"Account Number": acc_no})
#     if account:
#         print("Account found! Details will be fetched automatically.")
#         name = account["Name"]
#         age = account["Age"]
#         gen = account["Gender"]
#         dob = account["DOB"]
#         phone = account["Phone_Number"]
#         email = account["Email_Id"]
#         bal = account["Balance"]
#         add = account["Address"]
#     else:
#         print("Account not found! Please enter all details.")
#         name = input("Enter the account holder name: ")
#         age = int(input("Enter the age of account holder: "))
#         gen = input("Male(M) or Female(F): ")
#         dob = input("ENter the Account holder Date of Birth:")
#         phone = int(input("Enter the phone number of Account holder:"))
#         email = input("Enter the email-Id of Account holder:")
#         bal = float(input("Enter the account holder balance deposited: "))
#         add = input("Enter the account holder address: ")
#     loan = int(input("ENter the amount of loan issued: "))
#     time = int(input("For how much year it issued for: "))
#     loan_acc_no = random.randint(10**15, 10**16-1)
#     collection_loan.insert_one({
#         "Name": name,
#         "Age": age,
#         "Gender": gen,
#         "DOB": dob,
#         "Phone_Number": phone,
#         "Email_Id": email,
#         "Balance": bal,
#         "Address": add,
#         "Account Number": acc_no,
#         "Loan Account Number": loan_acc_no,
#         "Loan Amount": loan,
#         "Loan Time": time
#     })
#     print("Your account number is ", acc_no)
#     print("Your loan account number is", loan_acc_no)
#     print("Loan Account open Successfully!")
#     print("More Loan Account want to add?")
#     y = input("Y/N: ")
#     if y != 'N' or y == 'n':
#         loan(acc)

# def display_loan(acc):
#     collection = db['Loan Account']
#     x = int(input("Enter Loan Account Number or Account Number: "))
#     results = list(collection.find({"Loan Account Number": x}))
#     if results:
#         for doc in results:
#             for key, value in doc.items():
#                 if key != "_id":
#                     print(f"{key}: {value}")
#     results = list(collection.find({"Account Number": x}))
#     if results:
#         for doc in results:
#             for key, value in doc.items():
#                 if key != "_id":
#                     print(f"{key}: {value}")
#     if results:
#         for doc in results:
#             for key, value in doc.items():
#                 if key == "_id":
#                     print("Account not found!")

# def edit(acc):
#     a = input("what type of account do you have:\nBank Saving Account(S)\nBank Business Account(B)\nloan account(L)\n>>>")
#     if a == 'L' or a == 'l':
#         x = int(input("Enter the Loan account Number: "))
#         collection = db['Loan Account']
#         if collection.find_one({"Loan Account Number": x}):
#             print("What do you want to edit?")
#             print("1. Name")
#             print("2. Age")
#             print("3. Gender")
#             print("4. Date of Birth")
#             print("5. Phone Number")
#             print("6. Email")
#             print("7. Address")
#             print("8. Loan Amount")
#             print("9. Loan Time")
#             choice = input("Choose your option>>> ")
#             if choice == '1':
#                 new_name = input("Enter new name: ")
#                 collection.update_one({"Loan Account Number": x}, {"$set": {"Name": new_name}})
#                 print("Name has been changed!")
#             elif choice == '2':
#                 new_age = int(input("Enter new age: "))
#                 collection.update_one({"Loan Account Number": x}, {"$set": {"Age": new_age}})
#                 print("Age has been changed!")
#             elif choice == '3':
#                 new_gen = input("Enter new gender (M/F): ")
#                 collection.update_one({"Loan Account Number": x}, {"$set": {"Gender": new_gen}})
#                 print("Gender has been changed!")
#             elif choice == '4':
#                 new_dob = input("Enter new date of birth: ")
#                 collection.update_one({"Loan Account Number": x}, {"$set": {"DOB": new_dob}})
#                 print("Date of Birth has been changed!")
#             elif choice == '5':
#                 new_phone = int(input("Enter new phone number: "))
#                 collection.update_one({"Loan Account Number": x}, {"$set": {"Phone_Number": new_phone}})
#                 print("Phone Number has been changed!")
#             elif choice == '6':
#                 new_email = input("Enter new email: ")
#                 collection.update_one({"Loan Account Number": x}, {"$set": {"Email_Id": new_email}})
#                 print("Email has been changed!")
#             elif choice == '7':
#                 new_add = input("Enter new address: ")
#                 collection.update_one({"Loan Account Number": x}, {"$set": {"Address": new_add}})
#                 print("Address has been changed!")
#             elif choice == '8':
#                 new_loan = int(input("Enter new loan amount: "))
#                 collection.update_one({"Loan Account Number": x}, {"$set": {"Loan Amount": new_loan}})
#                 print("Loan Amount has been changed!")
#             elif choice == '9':
#                 new_time = int(input("Enter new loan time: "))
#                 collection.update_one({"Loan Account Number": x}, {"$set": {"Loan Time": new_time}})
#                 print("Loan Time has been changed!")
#             else:
#                 print("Invalid input")
#         else:
#             print("Account not found!")
#     elif a == 'S' or a == 's':
#         x = int(input("Enter the bank account Number: "))
#         collection = db['Bank Saving Account']
#         if collection.find_one({"Account Number": x}):
#             print("What do you want to edit?")
#             print("1. Name")
#             print("2. Age")
#             print("3. Gender")
#             print("4. Date of Birth")
#             print("5. Phone Number")
#             print("6. Email")
#             print("7. Address")
#             print("8. Balance")
#             choice = input("Choose your option>>> ")
#             if choice == '1':
#                 new_name = input("Enter new name: ")
#                 collection.update_one({"Account Number": x}, {"$set": {"Name": new_name}})
#                 print("Name has been changed!")
#             elif choice == '2':
#                 new_age = int(input("Enter new age: "))
#                 collection.update_one({"Account Number": x}, {"$set": {"Age": new_age}})
#                 print("Age has been changed!")
#             elif choice == '3':
#                 new_gen = input("Enter new gender (M/F): ")
#                 collection.update_one({"Account Number": x}, {"$set": {"Gender": new_gen}})
#                 print("Gender has been changed!")
#             elif choice == '4':
#                 new_dob = input("Enter new date of birth: ")
#                 collection.update_one({"Account Number": x}, {"$set": {"DOB": new_dob}})
#                 print("Date of Birth has been changed!")
#             elif choice == '5':
#                 new_phone = int(input("Enter new phone number: "))
#                 collection.update_one({"Account Number": x}, {"$set": {"Phone_Number": new_phone}})
#                 print("Phone Number has been changed!")
#             elif choice == '6':
#                 new_email = input("Enter new email: ")
#                 collection.update_one({"Account Number": x}, {"$set": {"Email_Id": new_email}})
#                 print("Email has been changed!")
#             elif choice == '7':
#                 new_add = input("Enter new address: ")
#                 collection.update_one({"Account Number": x}, {"$set": {"Address": new_add}})
#                 print("Address has been changed!")
#             elif choice == '8':
#                 new_bal = float(input("Enter new balance: "))
#                 collection.update_one({"Account Number": x}, {"$set": {"Balance": new_bal}})
#                 print("Balance has been changed!")
#             else:
#                 print("Invalid input")
#         else:
#             print("Account not found!")
#     elif a == 'B' or a == 'b':
#         x = int(input("Enter the bank account Number: "))
#         collection = db['Bank Business Account']
#         if collection.find_one({"Account Number": x}):
#             print("What do you want to edit?")
#             print("1. Name")
#             print("2. Age")
#             print("3. Gender")
#             print("4. Date of Birth")
#             print("5. Phone Number")
#             print("6. Email")
#             print("7. Address")
#             print("8. Balance")
#             choice = input("Choose your option>>> ")
#             if choice == '1':
#                 new_name = input("Enter new name: ")
#                 collection.update_one({"Account Number": x}, {"$set": {"Name": new_name}})
#                 print("Name has been changed!")
#             elif choice == '2':
#                 new_age = int(input("Enter new age: "))
#                 collection.update_one({"Account Number": x}, {"$set": {"Age": new_age}})
#                 print("Age has been changed!")
#             elif choice == '3':
#                 new_gen = input("Enter new gender (M/F): ")
#                 collection.update_one({"Account Number": x}, {"$set": {"Gender": new_gen}})
#                 print("Gender has been changed!")
#             elif choice == '4':
#                 new_dob = input("Enter new date of birth: ")
#                 collection.update_one({"Account Number": x}, {"$set": {"DOB": new_dob}})
#                 print("Date of Birth has been changed!")
#             elif choice == '5':
#                 new_phone = int(input("Enter new phone number: "))
#                 collection.update_one({"Account Number": x}, {"$set": {"Phone_Number": new_phone}})
#                 print("Phone Number has been changed!")
#             elif choice == '6':
#                 new_email = input("Enter new email: ")
#                 collection.update_one({"Account Number": x}, {"$set": {"Email_Id": new_email}})
#                 print("Email has been changed!")
#             elif choice == '7':
#                 new_add = input("Enter new address: ")
#                 collection.update_one({"Account Number": x}, {"$set": {"Address": new_add}})
#                 print("Address has been changed!")
#             elif choice == '8':
#                 new_bal = float(input("Enter new balance: "))
#                 collection.update_one({"Account Number": x}, {"$set": {"Balance": new_bal}})
#                 print("Balance has been changed!")
#             else:
#                 print("Invalid input")
#         else:
#             print("Account not found!")
#     else:
#         print("Invalid input try again later")

# def delete(acc):
#     a = input("what type of account you want to delete\nBank Saving Account(S)\nBank Business Account(B)\nloan account(L)\n>>>")
#     if a == 'L' or a == 'l':
#         x = int(input("Enter the Loan account Number: "))
#         collection = db['Loan Account']
#         if collection.find_one({"Loan Account Number": x}):
#             collection.delete_one({"Loan Account Number": x})
#             print("Deletion process successful!!!")
#         else:
#             print("Account doesn't exists")
#     elif a == 'B' or a == 'b':
#         x = int(input("Enter the bank account Number: "))
#         collection = db['Bank Business Account']
#         if collection.find_one({"Account Number": x}):
#             collection.delete_one({"Account Number": x})
#             print("Deletion process successful!!!")
#         else:
#             print("Account doesn't exists")
#     elif a == 'S' or a == 's':
#         x = int(input("Enter the bank account Number: "))
#         collection = db['Bank Saving Account']
#         if collection.find_one({"Account Number": x}):
#             collection.delete_one({"Account Number": x})
#             print("Deletion process successful!!!")
#         else:
#             print("Account doesn't exists")
#     else:
#         print("Invalid input")



# def main():
#     acc=[]
#     while True:
#         print("\nWelcome to your Bank")
#         print("1. Add Bank Account")
#         print("2. Display Account")
#         print("3. Add Loan Account")
#         print("4. Display Loan Account")
#         print("5. Change in existing Account")
#         print("6. Delete Existing Account")
#         print("7. Exit")
#         choice = input("Choose an option: ")

#         if choice == '1':
#             acc_hol(acc)
#         elif choice == '2':
#             display(acc)
#         elif choice == '3':
#             loan(acc)
#         elif choice == '4':
#             display_loan(acc)
#         elif choice == '5':
#             edit(acc)
#         elif choice == '6':
#             delete(acc)
#         elif choice == '7':
#             print("Exiting.....")
#             break
#         else:
#             print("Invalid input")

# if __name__ == "__main__":
#     main()


# class Circle:
#     # Class variable for PI
#     PI = 3.14159

#     def __init__(self, radius):
#         # Instance variable
#         self.radius = radius

#     def area(self):
#         # Calculate area using formula: πr²
#         return Circle.PI * self.radius ** 2

#     def circum(self):
#         # Calculate circumference using formula: 2πr
#         return 2 * Circle.PI * self.radius

#     def display(self):
#         # Display area and perimeter
#         print(f"Radius {self.radius:.0f}")
#         print(f"Area: {self.area():.5f}")
#         print(f"Circumference: {self.circum():.5f}")

# # Example usage
# if __name__ == "__main__":
#     # Create a circle with radius 5
#     x = float(input("Enter the radius of the circle: "))
#     circle = Circle(x)
#     circle.display()


# class Employee:
#     # Class variable to keep track of total employees
#     total_employees = 0
#     total_salary = 0
#     employees_list = []  # List to store all employee objects

#     def __init__(self):
#         self.name = ""
#         self.designation = ""
#         self.salary = 0
#         Employee.total_employees += 1
#         Employee.employees_list.append(self)

#     def getdata(self):
#         # Method to get employee details
#         self.name = input("Enter employee name: ")
#         self.designation = input("Enter employee designation: ")
#         while True:
#             try:
#                 self.salary = float(input("Enter employee salary: "))
#                 if self.salary < 0:
#                     print("Salary cannot be negative! Please enter again.")
#                     continue
#                 break
#             except ValueError:
#                 print("Please enter a valid number for salary!")
#         Employee.total_salary += self.salary

#     def display(self):
#         # Method to display employee information
#         print("\nEmployee Details:")
#         print(f"Name: {self.name}")
#         print(f"Designation: {self.designation}")
#         print(f"Salary: ₹{self.salary:,.2f}")

#     @classmethod
#     def average(cls):
#         # Class method to calculate average salary
#         if cls.total_employees == 0:
#             return 0
#         return cls.total_salary / cls.total_employees

#     @classmethod
#     def display_all_employees(cls):
#         # Class method to display all employees
#         print(f"\nTotal number of employees: {cls.total_employees}")
#         print(f"Average salary: ₹{cls.average():,.2f}")
#         print("\nAll Employees:")
#         for emp in cls.employees_list:
#             emp.display()

# # Example usage
# if __name__ == "__main__":
#     while True:
#         print("\nEmployee Management System")
#         print("1. Add new employee")
#         print("2. Display all employees")
#         print("3. Exit")
#         choice = input("Enter your choice (1-3): ")

#         if choice == '1':
#             emp = Employee()
#             emp.getdata()
#             print("Employee added successfully!")
#         elif choice == '2':
#             Employee.display_all_employees()
#         elif choice == '3':
#             print("Thank you for using Employee Management System!")
#             break
#         else:
#             print("Invalid choice! Please try again.")


# class Number:
#     def __init__(self):
#         self.numbers = []

#     def insert_element(self):
#         n = int(input("Enter how many numbers: "))
#         for i in range(n):
#             num = float(input(f"Enter number {i+1}: "))
#             self.numbers.append(num)

#     def find_max(self):
#         if self.numbers:
#             print(f"Maximum number is: {max(self.numbers)}")
#         else:
#             print("List is empty!")


# num_list = Number()
# num_list.insert_element()
# num_list.find_max()



# class A:
#     def __init__(self):
#         self.x = 0
#     def update(self, value):
#         self.x += value
# a = A()
# a.update(5)
# print(a.x)


# class Numbers:
#     # Class attribute
#     MULTIPLIER = 10

#     def __init__(self, x, y):
#         # Verify that x and y are numbers
#         if not (isinstance(x, (int, float)) and isinstance(y, (int, float))):
#             raise ValueError("x and y must be numbers")
#         self.x = x
#         self.y = y

#     def add(self):
#         # Instance method to add x and y
#         return self.x + self.y

#     @classmethod
#     def multiply(cls, a):
#         # Verify that a is a number
#         if not isinstance(a, (int, float)):
#             raise ValueError("a must be a number")
#         return a * cls.MULTIPLIER

#     @staticmethod
#     def subtract(b, c):
#         # Verify that b and c are numbers
#         if not (isinstance(b, (int, float)) and isinstance(c, (int, float))):
#             raise ValueError("b and c must be numbers")
#         return b - c

#     def value(self):
#         # Method to return tuple of x and y
#         return (self.x, self.y)

# def run_test_cases():
#     print("Running test cases...")
#     print("-" * 40)

#     # Test Case 1: Basic operations
#     try:
#         num1 = Numbers(5, 10)
#         print("Test Case 1: Basic operations")
#         print(f"Input: x=5, y=10")
#         print(f"add() result: {num1.add()}")  # Expected: 15
#         print(f"multiply(5) result: {Numbers.multiply(5)}")  # Expected: 50
#         print(f"subtract(10, 3) result: {Numbers.subtract(10, 3)}")  # Expected: 7
#         print(f"value() result: {num1.value()}")  # Expected: (5, 10)
#         print("Test Case 1: PASSED")
#     except Exception as e:
#         print(f"Test Case 1: FAILED - {str(e)}")
#     print("-" * 40)

#     # Test Case 2: Negative numbers
#     try:
#         num2 = Numbers(-5, -10)
#         print("Test Case 2: Negative numbers")
#         print(f"Input: x=-5, y=-10")
#         print(f"add() result: {num2.add()}")  # Expected: -15
#         print(f"multiply(-5) result: {Numbers.multiply(-5)}")  # Expected: -50
#         print(f"subtract(-10, -3) result: {Numbers.subtract(-10, -3)}")  # Expected: -7
#         print(f"value() result: {num2.value()}")  # Expected: (-5, -10)
#         print("Test Case 2: PASSED")
#     except Exception as e:
#         print(f"Test Case 2: FAILED - {str(e)}")
#     print("-" * 40)

#     # Test Case 3: Decimal numbers
#     try:
#         num3 = Numbers(5.5, 10.5)
#         print("Test Case 3: Decimal numbers")
#         print(f"Input: x=5.5, y=10.5")
#         print(f"add() result: {num3.add()}")  # Expected: 16.0
#         print(f"multiply(5.5) result: {Numbers.multiply(5.5)}")  # Expected: 55.0
#         print(f"subtract(10.5, 3.5) result: {Numbers.subtract(10.5, 3.5)}")  # Expected: 7.0
#         print(f"value() result: {num3.value()}")  # Expected: (5.5, 10.5)
#         print("Test Case 3: PASSED")
#     except Exception as e:
#         print(f"Test Case 3: FAILED - {str(e)}")
#     print("-" * 40)

#     # Test Case 4: Invalid inputs
#     try:
#         print("Test Case 4: Invalid inputs")
#         # This should raise ValueError
#         num4 = Numbers("5", "10")
#         print("Test Case 4: FAILED - Should have raised ValueError")
#     except ValueError as e:
#         print(f"Test Case 4: PASSED - Caught expected ValueError: {str(e)}")
#     print("-" * 40)

# if __name__ == "__main__":
#     run_test_cases()


class student:
    def __init__(self, m1,m2):
        self.m1 = m1
        self.m2 = m2
    def add(self, other):
        m1 = self.m1 + self.m2
        m2 = self.m1 + self.m2
        