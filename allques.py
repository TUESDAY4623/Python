# def check_equal(num1, num2):
#     if num1 == num2:
#         return "Numbers are equal"
#     else:
#         return "Numbers are not equal"



# # Example usage
# print(check_equal(5, 5))
# print(check_equal(5, 10))

# def swap_numbers(a, b):
#     a, b = b, a
#     return a, b



# # Example usage
# a, b = 10, 20
# a, b = swap_numbers(a, b)
# print(f"Swapped numbers: a = {a}, b = {b}")

# def full_name(first_name, last_name):
#     return f"{first_name} {last_name}"



# # Example usage
# print(full_name("John", "Doe"))

# def average(*args):
#     return sum(args) / len(args)



# # Example usage
# print(average(10, 20, 30, 40))

# def is_even(num):
#     return num % 2 == 0



# # Example usage
# print(is_even(4))  # True
# print(is_even(5))  # False

# def time_to_minutes(hours, minutes):
#     return hours * 60 + minutes



# # Example usage

# print(time_to_minutes(2, 30))  # 150s

# def check_even_odd(num):
#     if num % 2 == 0:
#         return "Even"
#     else:
#         return "Odd"



# # Example usage
# print(check_even_odd(4))
# print(check_even_odd(5))

# def factorial(n):
#     if n == 0:
#         return 1
#     else:
#         return n * factorial(n - 1)
# x=int(input("Enter a number: "))
# print(factorial(x))

# def find_factors(n):
#     factors = []
#     for i in range(1, n + 1):
#         if n % i == 0:
#             factors.append(i)
#     return factors




# # Example usage
# print(find_factors(12))

# def power(base, exponent):
#     return base ** exponent



# # Example usage
# print(power(2, 3))

# def fibonacci(n):
#     fib_series = []
#     a, b = 0, 1
#     for _ in range(n):
#         fib_series.append(a)
#         a, b = b, a + b
#     return fib_series
# n = int(input("Enter the number of terms: "))
# print(fibonacci(n), sep=" ")



# # Example usage
# print(fibonacci(10))

# def is_palindrome(num):
#     return str(num) == str(num)[::-1]



# # Example usage
# print(is_palindrome(121))  # True
# print(is_palindrome(123))  # False




#write a program to add values in a list using extend method
# def add_values(lst, value):
#     lst.extend(value)
#     return lst
# print(add_values([1, 2, 3, 4], [5, 6, 7]))



#write a program to check how many times a number is repeated in a list
# def count_repeated(lst):
#     count = {}
#     for i in lst:
#         if i in count:
#             count[i] += 1
#         else:
#             count[i] = 1
#     return count
# print(count_repeated([1, 2, 3, 4, 1, 2, 1]))

#write a program to check how many times a number is repeated in a list using .count() method
# def count_repeated(lst):
#     count = {}
#     for i in lst:
#         count[i] = lst.count(i)
#     return count
# print(count_repeated([1, 2, 3, 4, 1, 2, 1]))


#write a program to add values in a list using append method
# def add_values(lst, value):
#     lst.append(value)
#     return lst
# list = [1, 2, 3, 4]
# lst = 5, 6, 7
# for list1 in lst:
#     list.append(list1)
# print(add_values(list, 8))
# print(list)


#write a program to add values in a list using while loop where we take user input
# def add_values(lst):
#     while True:
#         value = input("Enter a value: ")
#         if value == "exit":
#             break
#         elif value == "":
#             continue
#         lst.append(value)
#     return lst
# print("if you want a list enter values or type exit to stop")
# print(add_values([]))

#write a program to add values in a list using insert method
# def add_values(lst, value):
#     lst.insert(0, value)
#     return lst
# print(add_values([1, 2, 3, 4], 5))



#write a program to add value in a list using while loop where we take from user input and sort it
# def add_values(lst):
#     while True:
#         value = input("Enter a value: ")
#         if value == "exit":
#             break
#         elif value == "":
#             continue
#         lst.append(value)
#     lst.sort()
#     return lst
# print("if you want a list enter values or type exit to stop")
# print(add_values([]))


#write a program to add value in a list using while loop where we take from user input and sort it and if any value repeat it will print it single time
# def add_values(lst):
#     while True:
#         value = input("Enter a value: ")
#         if value == "exit":
#             break
#         elif value == "":
#             continue
#         lst.append(value)
#         lst = list(set(lst))
#     lst.sort()
#     return lst
# print("if you want a list enter values or type exit to stop")
# print(add_values([]))



#write a program to add value in a list using while loop where we take from user input and sort it and if any value repeat it will print it single time






#wrtie a program to count the number of vowels in a string
# def count_vowels(string):
#     vowels = "aeiou"
#     count = 0
#     for char in string:
#         if char in vowels:
#             count += 1
#     return count
# print(count_vowels("hello python"))



#write a function that return the sum and product of two numbers using unpacking method
# def sum_product(a, b):
#     x = a * b
#     Y = a + b
#     print(x)
#     print(Y)
# print(sum_product(5, 6))



#wrtie a program to print vowels in a string
# def print_vowels(string):
#     vowels = "aeiou"
#     for char in string:
#         if char in vowels:
#             print(char)

# print(print_vowels("hello python"))



#wrtie a program to print vowels in a string and make it in a sorted order and also remove repetiton word
# def print_vowels(string):
#     vowels = "aeiou"
#     vowels_list = []
#     for char in string:
#         if char in vowels:
#             vowels_list.append(char)
#     vowels_list = list(set(vowels_list))
#     vowels_list.sort()
#     return vowels_list
# print(print_vowels("hello python"))



#write a program to print prime number in a list using append method, sort it and remove repetition and take input from user
# def prime_number():
#     lst = []
#     while True:
#         value = input("Enter a value: ")
#         if value == "exit":
#             break
#         elif value == "":
#             continue
#         lst.append(int(value))
#     print(lst)
#     prime = []
#     for num in lst:
#         if num > 1:
#             for i in range(2, num):
#                 if num % i == 0:
#                     break
#             else:
#                 prime.append(num)
#     prime = list(set(prime))
#     prime.sort()
#     return prime
# print(prime_number())



#write a program to generate a list of square for number from 1 to 10 using list comprehensions
# print([i ** 2 for i in range(1, 11)])



# explain how fileheandling works
# File handling is an important part of any web application.
# Python has several functions for creating, reading, updating, and deleting files.
# The key function for working with files in Python is the open() function.
# The open() function takes two parameters; filename, and mode.
# There are four different methods (modes) for opening a file:
# "r" - Read - Default value. Opens a file for reading, error if the file does not exist
# "a" - Append - Opens a file for appending, creates the file if it does not exist
# "w" - Write - Opens a file for writing, creates the file if it does not exist
# "x" - Create - Creates the specified file, returns an error if the file exists
# In addition you can specify if the file should be handled as binary or text mode
# "t" - Text - Default value. Text mode
# "b" - Binary - Binary mode (e.g. images)
# To open a file for reading it is enough to specify the name of the file:
# f = open("demofile.txt")
# The code above is the same as:
# f = open("demofile.txt", "rt")
# Because "r" for read, and "t" for text are the default values, you do not need to specify them.
# Note: Make sure the file exists, or else you will get an error.
# To open the file, use the built-in open() function.
# The open() function returns a file object, which has a read() method for reading the content of the file:
# f = open("demofile.txt", "r")
# print(f.read())
# By default the read() method returns the whole text, but you can also specify how many characters you want to return:
# f = open("demofile.txt", "r")
# print(f.read(5))
# You can return one line by using the readline() method:
# f = open("demofile.txt", "r")
# print(f.readline())
# By looping through the lines of the file, you can read the whole file, line by line:
# f = open("demofile.txt", "r")
# for x in f:
#   print(x)
# Close the file when you are finish with it:
# f = open("demofile.txt", "r")
# print(f.readline())
# f.close()
# Note: You should always close your files, in some cases, due to buffering, changes made to a file may not show until you close the file.
# To write to an existing file, you must add a parameter to the open() function:
# "a" - Append - will append to the end of the file
# "w" - Write - will overwrite any existing content
# f = open("demofile.txt", "a")
# f.write("Now the file has more content!")
# f.close()
# Open the file "demofile2.txt" and overwrite the content:
# f = open("demofile2.txt", "w")
# f.write("Woops! I have deleted the content!")
# f.close()
# Create a New File
# To create a new file in Python, use the open() method, with one of the following parameters:
# "x" - Create - will create a file, returns an error if the file exist
# "a" - Append - will create a file if the specified file does not exist
# "w" - Write - will create a file if the specified file does not exist
# f = open("myfile.txt", "x")
# f = open("myfile.txt", "w")
# Delete a File
# To delete a file, you must import the OS module, and run its os.remove() function:
# import os
# os.remove("demofile.txt")
# Check if File exist:
# To avoid getting an error, you might want to check if the file exists before you try to delete it:
# import os
# if os.path.exists("demofile.txt"):
#   os.remove("demofile.txt")
# else:
#   print("The file does not exist")
# Delete Folder
# To delete an entire folder, use the os.rmdir() method:    
# import os
# os.rmdir("myfolder")
# Note: You can only remove empty folders.



# y=32
# while y >= 1:
#     print(y,end=' ')
#     y >>= 3


# def ch(val):
#     val += [4]
# my_list = [1, 2, 3]
# ch(my_list)
# print(my_list)


#write a python program that prompts the user to enter a string and determinewheather it is a palindrome or not
# def is_palindrome(string):
#     return string == string[::-1]
# string = input("Enter a string: ")
# if is_palindrome(string):
#     print("Palindrome")
# else:
#     print("Not Palindrome")


# #Program to print right angled triangle pattern

# Write a program that reads an integer N and prints a right-angled triangle pattern with N rows using stars (*) and pluses (+). The pattern should be as follows:
# • The first N-1 rows should each consist of stars. Each row should contain a number of stars equal to the row number
# • The last row(Nth row) should contain pluses. This row should have N pluses, each separated by a space.
# <
# Input format:
# • The input will be a single line containing an integer representing N.
# Output format:
# The output should consist of N lines:
# • The first N-1 lines should display stars, with the number of stars increasing with each line.
# • The final line should display pluses.
# There is a space after every star and plus.
# Note: For more clarification refer to the shown test cases.
# Sample Input:
# 4
# Sample Output:
# *
# * *
# * * *
# + + + +
# Sample Input:
# 5
# Sample Output:
# *
# * *
# * * *
# * * * *
# + + + + +
 #write a program of this
# n = int(input())
# for i in range(1, n):
#     print("* " * i)
# print("+ " * n)


