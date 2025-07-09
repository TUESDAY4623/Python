# #1
# # User se string input lenge
# user_string = input("Koi string enter karein: ")

# # Last 2 characters nikalne ke liye string slicing
# last_two = user_string[-2:]

# # Last 2 characters ko reverse karne ke liye
# reversed_last_two = last_two[::-1]

# # Dono strings ko concatenate karenge
# result = last_two + reversed_last_two

# print(f"Result: {result}")





# #2
# # Empty list create karenge
# numbers = []

# # 4 integers input lenge
# for i in range(4):
#     while True:
#         try:
#             num = int(input(f"Number {i+1} enter karein: "))
#             numbers.append(num)
#             break
#         except ValueError:
#             print("Sirf integer values enter karein!")

# # n ki value input lenge
# while True:
#     try:
#         n = int(input("\nMultiplier (n) enter karein: "))
#         break
#     except ValueError:
#         print("Sirf integer value enter karein!")

# # Original list print karenge
# print(f"\nOriginal list: {numbers}")

# # Second element (index 1) ko n se multiply karenge
# result = numbers[1] * n
# print(f"Second element ({numbers[1]}) × {n} = {result}")\









# #3
# nums = [int(input(f"Num {i+1}: ")) for i in range(6)]
# print(f"Original: {nums}")
# nums[3] = int(input("New value: "))
# print(f"Updated: {nums}")



# def div(a,b):
#     return a/b
# print(div(10,5))

# import random
# y = random.randint(10**15, 10**16-1)
# print(y)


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
