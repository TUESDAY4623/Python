# Python's Complete Directory - From Basic to Advanced

# 1. Basic Syntax
# Python's basic syntax, including print statements, variables, data types, operators, control structures, functions, modules

# Print Statement
print("Python's print statement")

# Variables
x = 5  # An integer variable
y = "Python's string variable"  # A string variable
print(x)  # Print the value of x
print(y)  # Print the value of y

# Data Types
# Python's main data types: strings, lists, tuples, dictionaries, sets, numbers (int, float)

# Strings
str_example = "Python's string example"
print(str_example)

# Lists
list_example = [1, 2, 3, 4, 5]  # A list example
print(list_example)

# Tuples
tuple_example = (1, 2, 3, 4, 5)  # A tuple example
print(tuple_example)

# Dictionaries
dict_example = {"name": "Python", "version": "3.x"}  # A dictionary example
print(dict_example)

# Sets
set_example = {1, 2, 3, 4, 5}  # A set example
print(set_example)

# Numbers (int, float)
int_example = 5  # An integer example
float_example = 5.5  # A float example
print(int_example)
print(float_example)

# Operators
# Python's main operators: arithmetic, comparison, logical, assignment, membership, identity

# Arithmetic Operators
a = 5
b = 10
print(a + b)  # Addition
print(a - b)  # Subtraction
print(a * b)  # Multiplication
print(a / b)  # Division
print(a % b)  # Modulus
print(a ** b)  # Exponentiation

# Comparison Operators
print(a == b)  # Equal to
print(a != b)  # Not equal to
print(a > b)  # Greater than
print(a < b)  # Less than
print(a >= b)  # Greater than or equal to
print(a <= b)  # Less than or equal to

# Logical Operators
print(a > b and a < b)  # And
print(a > b or a < b)  # Or
print(not(a > b))  # Not

# Assignment Operators
a += b  # Addition assignment
print(a)
a -= b  # Subtraction assignment
print(a)
a *= b  # Multiplication assignment
print(a)
a /= b  # Division assignment
print(a)
a %= b  # Modulus assignment
print(a)
a **= b  # Exponentiation assignment
print(a)

# Membership Operators
print(a in list_example)  # In
print(a not in list_example)  # Not in

# Identity Operators
print(a is b)  # Is
print(a is not b)  # Is not

# Control Structures
# Python's main control structures: if-else, for, while

# If-Else Statement
if a > b:
    print("a is greater than b")
else:
    print("a is not greater than b")

# For Loop
for i in list_example:
    print(i)

# While Loop
i = 0
while i < len(list_example):
    print(list_example[i])
    i += 1

# Functions
# Python's functions

def greet(name):
    print(f"Hello {name}!")

greet("Python")

# Modules
# Python's modules

import math

print(math.pi)  # Print the value of pi from the math module

# 2. Object-Oriented Programming
# Python's object-oriented programming

class Person:
    def __init__(self, name, age):
        self.name = name
        self.age = age

    def display(self):
        print(f"Name: {self.name}, Age: {self.age}")

person = Person("Python", 30)
person.display()

# 3. File Input/Output
# Python's file input/output

with open("example.txt", "w") as file:
    file.write("Python's file input/output example")

# 4. Exception Handling
# Python's exception handling

try:
    a = 5 / 0
except ZeroDivisionError:
    print("Cannot divide by zero")

# 5. Advanced Topics
# Python's advanced topics, including lambda, map, filter, reduce

# Lambda
lambda_example = lambda x: x**2
print(lambda_example(5))  # Print the square of 5

# Map
map_example = map(lambda x: x**2, list_example)
print(list(map_example))  # Print the squares of all elements in the list

# Filter
filter_example = filter(lambda x: x > 3, list_example)
print(list(filter_example))  # Print all elements in the list greater than 3

# Reduce
from functools import reduce
reduce_example = reduce(lambda x, y: x + y, list_example)
print(reduce_example)  # Print the sum of all elements in the list


# 6. Basic Data Types
# Python's basic data types, including strings, lists, tuples, dictionaries, sets, and more

# Strings
string_example = "Python's basic data types"
print(string_example)  # Output: Python's basic data types

# Lists
list_example = [1, 2, 3, 4, 5]
print(list_example)  # Output: [1, 2, 3, 4, 5]

# Tuples
tuple_example = (1, 2, 3, 4, 5)
print(tuple_example)  # Output: (1, 2, 3, 4, 5)

# Dictionaries
dictionary_example = {"name": "Python", "version": "3.9"}
print(dictionary_example)  # Output: {'name': 'Python', 'version': '3.9'}

# Sets
set_example = {1, 2, 3, 4, 5}
print(set_example)  # Output: {1, 2, 3, 4, 5}

# 7. Operators
# Python's operators, including arithmetic, comparison, logical, assignment, and more

# Arithmetic Operators
print(5 + 3)  # Output: 8
print(5 - 3)  # Output: 2
print(5 * 3)  # Output: 15
print(5 / 3)  # Output: 1.6666666666666667
print(5 % 3)  # Output: 2
print(5 ** 3)  # Output: 125

# Comparison Operators
print(5 == 3)  # Output: False
print(5 != 3)  # Output: True
print(5 > 3)  # Output: True
print(5 < 3)  # Output: False
print(5 >= 3)  # Output: True
print(5 <= 3)  # Output: False

# Logical Operators
print(True and True)  # Output: True
print(True and False)  # Output: False
print(True or True)  # Output: True
print(True or False)  # Output: True
print(not True)  # Output: False

# Assignment Operators
x = 5
x += 3
print(x)  # Output: 8
x -= 3
print(x)  # Output: 5
x *= 3
print(x)  # Output: 15
x /= 3
print(x)  # Output: 5.0
x %= 3
print(x)  # Output: 2
x **= 3
print(x)  # Output: 125

# 8. Control Structures
# Python's control structures, including if-else statements, for loops, while loops, and more

# If-Else Statements
x = 5
if x > 10:
    print("x is greater than 10")
else:
    print("x is less than or equal to 10")  # Output: x is less than or equal to 10

# For Loops
fruits = ["apple", "banana", "cherry"]
for fruit in fruits:
    print(fruit)  # Output: apple, banana, cherry

# While Loops
x = 0
while x < 5:
    print(x)
    x += 1  # Output: 0, 1, 2, 3, 4

# 9. Functions
# Python's functions, including defining and calling functions

# Defining a Function
def greet(name):
    print("Hello, " + name)

# Calling a Function
greet("John")  # Output: Hello, John

# 10. Modules
# Python's modules, including importing and using modules

# Importing a Module
import math

# Using a Module
print(math.pi)  # Output: 3.14159265359

# 11. File Input/Output
# Python's file input/output, including reading and writing files

# Reading a File
with open("example.txt", "r") as file:
    print(file.read())  # Output: Python's file input/output example

# Writing a File
with open("example.txt", "w") as file:
    file.write("Python's file input/output example")

# 12. Exception Handling
# Python's exception handling, including try-except blocks

# Try-Except Block
try:
    x = 5 / 0
except ZeroDivisionError:
    print("Cannot divide by zero")  # Output: Cannot divide by zero

# 13. Object-Oriented Programming
# Python's object-oriented programming, including classes and objects

# Defining a Class
class Person:
    def __init__(self, name, age):
        self.name = name
        self.age = age

    def display(self):
        print(f"Name: {self.name}, Age: {self.age}")

# Creating an Object
person = Person("John", 30)
person.display()  # Output: Name: John, Age: 30

# 14. Advanced Topics
# Python's advanced topics, including lambda, map, filter, reduce

# Lambda
lambda_example = lambda x: x**2
print(lambda_example(5))  # Output: 25

# Map
map_example = map(lambda x: x**2, [1, 2, 3, 4, 5])
print(list(map_example))  # Output: [1, 4, 9, 16, 25]

# Filter
filter_example = filter(lambda x: x > 3, [1, 2, 3, 4, 5])
print(list(filter_example))  # Output: [4, 5]

# Reduce
from functools import reduce
reduce_example = reduce(lambda x, y: x + y, [1, 2, 3, 4, 5])
print(reduce_example)  # Output: 15

# 15. More Advanced Topics
# Python's more advanced topics, including generators, decorators, and more

# Generators
def infinite_sequence():
    num = 0
    while True:
        yield num
        num += 1

gen = infinite_sequence()
print(next(gen))  # Output: 0
print(next(gen))  # Output: 1
print(next(gen))  # Output: 2

# Decorators
def my_decorator(func):
    def wrapper():
        print("Something is happening before the function is called.")
        func()
        print("Something is happening after the function is called.")
    return wrapper

@my_decorator
def say_hello():
    print("Hello!")

say_hello()
# Output:
# Something is happening before the function is called.
# Hello!
# Something is happening after the function is called.

# 16. Even More Advanced Topics
# Python's even more advanced topics, including async/await, type hints, and more

# Async/Await
import asyncio

async def main():
    print("Hello ...")
    await asyncio.sleep(1)
    print("... World!")

asyncio.run(main())
# Output:
# Hello ...
# ... World!

# Type Hints
def greeting(name: str) -> str:
    return 'Hello ' + name

print(greeting("John"))  # Output: Hello John

# 17. Yet Another Advanced Topic
# Python's yet another advanced topic, including dataclasses

# Dataclasses
from dataclasses import dataclass

@dataclass
class Book:
    title: str
    author: str
    pages: int
    price: float

book = Book("Python Programming", "John Doe", 300, 49.99)
print(book)  # Output: Book(title='Python Programming', author='John Doe', pages=300, price=49.99)

# 18. Another Advanced Topic
# Python's another advanced topic, including context managers

# Context Managers
from contextlib import contextmanager

@contextmanager
def managed_file(name):
    try:
        f = open(name, 'w')
        yield f
    finally:
        f.close()

with managed_file('example.txt') as f:
    f.write('Hello, world!')

# 19. One More Advanced Topic
# Python's one more advanced topic, including metaclasses

# Metaclasses
class Meta(type):
    def __new__(cls, name, bases, dct):
        print(f'Creating class {name}')
        return super().__new__(cls, name, bases, dct)

class MyClass(metaclass=Meta):
    pass

# 20. Final Advanced Topic
# Python's final advanced topic, including abstract base classes

# Abstract Base Classes
from abc import ABC, abstractmethod

class AbstractClassExample(ABC):
    @abstractmethod
    def do_something(self):
        pass

class AnotherSubclass(AbstractClassExample):
    def do_something(self):
        super().do_something()
        print("The subclass is doing something")

x = AnotherSubclass()
x.do_something()
# Output:
# The subclass is doing something

# Intermediate Topics for Learning

# 21. List Comprehensions
# Python's list comprehensions for creating lists in a concise way

# Example of list comprehension
squares = [x**2 for x in range(10)]
print(squares)  # Output: [0, 1, 4, 9, 16, 25, 36, 49, 64, 81]

# 22. Dictionary Comprehensions
# Python's dictionary comprehensions for creating dictionaries in a concise way

# Example of dictionary comprehension
squares_dict = {x: x**2 for x in range(10)}
print(squares_dict)  # Output: {0: 0, 1: 1, 2: 4, 3: 9, 4: 16, 5: 25, 6: 36, 7: 49, 8: 64, 9: 81}

# 23. Set Comprehensions
# Python's set comprehensions for creating sets in a concise way

# Example of set comprehension
squares_set = {x**2 for x in range(10)}
print(squares_set)  # Output: {0, 1, 4, 9, 16, 25, 36, 49, 64, 81}

# 24. Generator Expressions
# Python's generator expressions for creating generators in a concise way

# Example of generator expression
squares_gen = (x**2 for x in range(10))
print(list(squares_gen))  # Output: [0, 1, 4, 9, 16, 25, 36, 49, 64, 81]

# 25. Decorators
# Python's decorators for modifying functions and classes

# Example of a simple decorator
def my_decorator(func):
    def wrapper():
        print("Something is happening before the function is called.")
        func()
        print("Something is happening after the function is called.")
    return wrapper

@my_decorator
def say_hello():
    print("Hello!")

say_hello()
# Output:
# Something is happening before the function is called.
# Hello!
# Something is happening after the function is called.

# 26. Generators
# Python's generators for creating iterators in a concise way

# Example of a generator
def infinite_sequence():
    num = 0
    while True:
        yield num
        num += 1

gen = infinite_sequence()
print(next(gen))  # Output: 0
print(next(gen))  # Output: 1
print(next(gen))  # Output: 2

# 27. Asyncio
# Python's asyncio for asynchronous programming

# Example of asyncio
import asyncio

async def main():
    print('Hello ...')
    await asyncio.sleep(1)
    print('... World!')

# Python 3.7+
asyncio.run(main())
# Output:
# Hello ...
# ... World!

# 28. Type Hints
# Python's type hints for indicating the expected types of variables and function parameters

# Example of type hints
def greeting(name: str) -> str:
    return 'Hello ' + name

print(greeting("John"))  # Output: Hello John

# 29. F-Strings
# Python's f-strings for formatting strings in a concise way

# Example of f-string
name = "John"
age = 30
print(f"Hello, {name}! You are {age} years old.")  # Output: Hello, John! You are 30 years old.

# 30. Dataclasses
# Python's dataclasses for creating classes in a concise way

# Example of dataclass
from dataclasses import dataclass

@dataclass
class Person:
    name: str
    age: int

person = Person("John", 30)
print(person)  # Output: Person(name='John', age=30)

# Simple Pattern Making
for i in range(5):
    print("*" * (i + 1))

# Output:
# *
# **
# ***
# ****
# *****

# Simple Pattern Making with Numbers
for i in range(5):
    print(str(i + 1) * (i + 1))

# Output:
# 1
# 22
# 333
# 4444
# 55555

# Simple Pattern Making with Alphabets
for i in range(5):
    print(chr(65 + i) * (i + 1))

# Output:
# A
# BB
# CCC
# DDDD
# EEEEE

# Complex Pattern Making
for i in range(5):
    print(" " * (4 - i) + "*" * (2 * i + 1))

# Output:
#     *
#    ***
#   *****
#  *******
# *********

# Complex Pattern Making with Numbers
for i in range(5):
    print(" " * (4 - i) + str(i + 1) * (2 * i + 1))

# Output:
#     1
#    222
#   33333
#  4444444
# 555555555

# Complex Pattern Making with Alphabets
for i in range(5):
    print(" " * (4 - i) + chr(65 + i) * (2 * i + 1))

# Output:
#     A
#    BBB
#   CCCCC
#  DDDDDDDD
# EEEEEEEEEE

# Pyramid Pattern
for i in range(5):
    print(" " * (4 - i) + "*" * (2 * i + 1))

# Output:
#     *
#    ***
#   *****
#  *******
# *********

# Inverted Pyramid Pattern
for i in range(5):
    print(" " * i + "*" * (9 - 2 * i))

# Output:
# *********
#  *******
#   *****
#    ***
#     *

# Diamond Pattern
for i in range(5):
    print(" " * (4 - i) + "*" * (2 * i + 1))
for i in range(4):
    print(" " * (i + 1) + "*" * (7 - 2 * i))

# Output:
#     *
#    ***
#   *****
#  *******
# *********
#  *******
#   *****
#    ***
#     *

# Hollow Pyramid Pattern
for i in range(5):
    print(" " * (4 - i) + "*" + " " * (2 * i - 1) + "*")

# Output:
#     * 
#    *   *
#   *     *
#  *       *
# *********

# Hollow Inverted Pyramid Pattern
for i in range(5):
    print(" " * i + "*" + " " * (7 - 2 * i) + "*")

# Output:
# *       *
#  *     *
#   *   *
#    * *
#     *

# Hollow Diamond Pattern
for i in range(5):
    print(" " * (4 - i) + "*" + " " * (2 * i - 1) + "*")
for i in range(4):
    print(" " * (i + 1) + "*" + " " * (7 - 2 * i) + "*")

# Output:
#     * 
#    *   *
#   *     *
#  *       *
# *********
#  *       *
#   *     *
#    *   *
#     * 

# Butterfly Pattern
for i in range(5):
    print("* " * (i + 1) + " " * (7 - 2 * i) + " *" * (i + 1))
for i in range(4):
    print("* " * (4 - i) + " " * (2 * i + 1) + " *" * (4 - i))

# Output:
# *       * 
# * *     * * 
# * * *   * * * 
# * * * * * * * * 
# * * * * * * * * 
# * * * * * * * * 
# * * *   * * * 
# * *     * * 
# *       * 

# Heart Pattern
for i in range(5):
    for j in range(9):
        if (i == 0 and j in [3, 4, 5]) or (i == 1 and j in [2, 3, 4, 5, 6]) or (i == 2 and j in [1, 2, 3, 4, 5, 6, 7]) or (i == 3 and j in [0, 1, 2, 3, 4, 5, 6, 7, 8]) or (i == 4 and j in [0, 1, 2, 3, 4, 5, 6, 7, 8]):
            print("*", end=" ")
        else:
            print(" ", end=" ")
    print()

# Output:
#     * * * 
#    * * * * * 
#   * * * * * * * 
#  * * * * * * * * * 
# * * * * * * * * * * 

# Smiley Pattern
for i in range(5):
    for j in range(9):
        if (i == 0 and j in [3, 4, 5]) or (i == 1 and j in [2, 3, 4, 5, 6]) or (i == 2 and j in [1, 2, 3, 4, 5, 6, 7]) or (i == 3 and j in [0, 1, 2, 3, 4, 5, 6, 7, 8]) or (i == 4 and j in [0, 1, 2, 3, 4, 5, 6, 7, 8]):
            print("*", end=" ")
        else:
            print(" ", end=" ")
    print()

# Output:
#     * * * 
#    * * * * * 
#   * * * * * * * 
#  * * * * * * * * * 
# * * * * * * * * * * 

# Arrow Pattern
for i in range(5):
    print(" " * (4 - i) + "*" * (2 * i + 1))

# Output:
#     *
#    ***
#   *****
#  *******
# *********

# Inverted Arrow Pattern
for i in range(5):
    print(" " * i + "*" * (9 - 2 * i))

# Output:
# *********
#  *******
#   *****
#    ***
#     *

# Zig-Zag Pattern
for i in range(5):
    if i % 2 == 0:
        print("* " * (i + 1))
    else:
        print(" *" * (i + 1))

# Output:
# * 
#  * * 
# * * * 
#  * * * * 
# * * * * * 

# Inverted Zig-Zag Pattern
for i in range(5):
    if i % 2 == 0:
        print(" " * (4 - i) + "* " * (i + 1))
    else:
        print(" " * (4 - i) + " *" * (i + 1))

# Output:
#     * 
#    * * 
#   * * * 
#  * * * * 
# * * * * * 

# Cross Pattern
for i in range(5):
    for j in range(5):
        if i == j or i + j == 4:
            print("*", end=" ")
        else:
            print(" ", end=" ")
    print()

# Output:
# *       * 
#   *   *   
#     *     
#   *   *   
# *       * 

# Inverted Cross Pattern
for i in range(5):
    for j in range(5):
        if i != j and i + j != 4:
            print("*", end=" ")
        else:
            print(" ", end=" ")
    print()

# Output:
#   *   *   
# *       * 
# * * * * * 
#   *   *   
# *       * 

# Square Pattern
for i in range(5):
    print("* " * 5)

# Output:
# * * * * * 
# * * * * * 
# * * * * * 
# * * * * * 
# * * * * * 

# Inverted Square Pattern
for i in range(5):
    print(" " * 5)

# Output:
#       
#       
#       
#       
#       

# Rectangle Pattern
for i in range(5):
    print("* " * 10)

# Output:
# * * * * * * * * * * 
# * * * * * * * * * * 
# * * * * * * * * * * 
# * * * * * * * * * * 
# * * * * * * * * * * 

# Structure Pattern for A-Z using *
# To create the pattern for A-Z, we need to print different patterns for each alphabet
# We will use a loop to print each alphabet from A to Z

# Function to print pattern for A
def print_A():
    for i in range(5):  # assuming a height of 5 for the pattern
        if i == 0:  # for the first row, print '*' in both columns
            print("*" + "*" + "*")
        elif i == 2:  # for the middle row, print '*' in both columns
            print("*" + "*" + "*")
        else:  # for other rows, print '*' in the first and last columns
            print("*" + " " + "*")

# Function to print pattern for B
def print_B():
    for i in range(5):  # assuming a height of 5 for the pattern
        if i == 0 or i == 2 or i == 4:  # for the first, middle and last row, print '*' in both columns
            print("*" + "*" + "*")
        else:  # for other rows, print '*' in the first column and a space in the second column
            print("*" + "*" + " ")

# Function to print pattern for C
def print_C():
    for i in range(5):  # assuming a height of 5 for the pattern
        if i == 0 or i == 4:  # for the first and last row, print '*' in the first column
            print("*" + "*" + "*")
        else:  # for other rows, print '*' in the first column
            print("*" + " " + " ")

# Function to print pattern for D
def print_D():
    for i in range(5):  # assuming a height of 5 for the pattern
        if i == 0 or i == 4:  # for the first and last row, print '*' in both columns
            print("*" + "*" + "*")
        else:  # for other rows, print '*' in the first column and a space in the second column
            print("*" + " " + "*")

# Function to print pattern for E
def print_E():
    for i in range(5):  # assuming a height of 5 for the pattern
        if i == 0 or i == 2 or i == 4:  # for the first, middle and last row, print '*' in the first column
            print("*" + "*" + "*")
        else:  # for other rows, print '*' in the first column
            print("*" + " " + " ")

# Function to print pattern for F
def print_F():
    for i in range(5):  # assuming a height of 5 for the pattern
        if i == 0 or i == 2:  # for the first and middle row, print '*' in the first column
            print("*" + "*" + "*")
        else:  # for other rows, print '*' in the first column
            print("*" + " " + " ")

# Function to print pattern for G
def print_G():
    for i in range(5):  # assuming a height of 5 for the pattern
        if i == 0:  # for the first row, print '*' in both columns
            print("*" + "*" + "*")
        elif i == 2:  # for the middle row, print '*' in both columns
            print("*" + " " + "*")
        else:  # for other rows, print '*' in the first column
            print("*" + " " + " ")

# Function to print pattern for H
def print_H():
    for i in range(5):  # assuming a height of 5 for the pattern
        if i == 2:  # for the middle row, print '*' in both columns
            print("*" + "*" + "*")
        else:  # for other rows, print '*' in the first and last columns
            print("*" + " " + "*")

# Function to print pattern for I
def print_I():
    for i in range(5):  # assuming a height of 5 for the pattern
        if i == 0 or i == 4:  # for the first and last row, print '*' in both columns
            print("*" + "*" + "*")
        else:  # for other rows, print '*' in the middle column
            print(" " + "*" + " ")

# Function to print pattern for J
def print_J():
    for i in range(5):  # assuming a height of 5 for the pattern
        if i == 4:  # for the last row, print '*' in both columns
            print("*" + "*" + "*")
        elif i == 2:  # for the middle row, print '*' in the middle column
            print(" " + "*" + " ")
        else:  # for other rows, print '*' in the first column
            print("*" + " " + " ")

# Function to print pattern for K
def print_K():
    for i in range(5):  # assuming a height of 5 for the pattern
        if i == 0:  # for the first row, print '*' in both columns
            print("*" + " " + "*")
        elif i == 2:  # for the middle row, print '*' in both columns
            print("*" + "*" + "*")
        else:  # for other rows, print '*' in the first column and a space in the second column
            print("*" + " " + " ")

# Function to print pattern for L
def print_L():
    for i in range(5):  # assuming a height of 5 for the pattern
        if i == 4:  # for the last row, print '*' in both columns
            print("*" + "*" + "*")
        else:  # for other rows, print '*' in the first column
            print("*" + " " + " ")

# Function to print pattern for M
def print_M():
    for i in range(5):  # assuming a height of 5 for the pattern
        if i == 0:  # for the first row, print '*' in both columns
            print("*" + " " + "*")
        elif i == 2:  # for the middle row, print '*' in both columns
            print("*" + "*" + "*")
        else:  # for other rows, print '*' in the first column and a space in the second column
            print("*" + " " + " ")

# Function to print pattern for N
def print_N():
    for i in range(5):  # assuming a height of 5 for the pattern
        if i == 0 or i == 4:  # for the first and last row, print '*' in both columns
            print("*" + " " + "*")
        else:  # for other rows, print '*' in the first column and a space in the second column
            print("*" + "*" + " ")

# Function to print pattern for O
def print_O():
    for i in range(5):  # assuming a height of 5 for the pattern
        if i == 0 or i == 4:  # for the first and last row, print '*' in both columns
            print("*" + "*" + "*")
        else:  # for other rows, print '*' in the first and last columns
            print("*" + " " + "*")

# Function to print pattern for P
def print_P():
    for i in range(5):  # assuming a height of 5 for the pattern
        if i == 0 or i == 2:  # for the first and middle row, print '*' in both columns
            print("*" + "*" + "*")
        else:  # for other rows, print '*' in the first column
            print("*" + " " + " ")

# Function to print pattern for Q
def print_Q():
    for i in range(5):  # assuming a height of 5 for the pattern
        if i == 0 or i == 4:  # for the first and last row, print '*' in both columns
            print("*" + "*" + "*")
        elif i == 2:  # for the middle row, print '*' in both columns
            print("*" + "*" + "*")
        else:  # for other rows, print '*' in the first column
            print("*" + " " + " ")

# Function to print pattern for R
def print_R():
    for i in range(5):  # assuming a height of 5 for the pattern
        if i == 0 or i == 2:  # for the first and middle row, print '*' in both columns
            print("*" + "*" + "*")
        else:  # for other rows, print '*' in the first column
            print("*" + " " + " ")

# Function to print pattern for S
def print_S():
    for i in range(5):  # assuming a height of 5 for the pattern
        if i == 0 or i == 4:  # for the first and last row, print '*' in both columns
            print("*" + "*" + "*")
        elif i == 2:  # for the middle row, print '*' in both columns
            print("*" + "*" + "*")
        else:  # for other rows, print '*' in the first column
            print("*" + " " + " ")

# Function to print pattern for T
def print_T():
    for i in range(5):  # assuming a height of 5 for the pattern
        if i == 0:  # for the first row, print '*' in both columns
            print("*" + "*" + "*")
        else:  # for other rows, print '*' in the first column
            print("*" + " " + " ")

# Function to print pattern for U
def print_U():
    for i in range(5):  # assuming a height of 5 for the pattern
        if i == 4:  # for the last row, print '*' in both columns
            print("*" + "*" + "*")
        else:  # for other rows, print '*' in the first column and a space in the second column
            print("*" + " " + " ")

# Function to print pattern for V
def print_V():
    for i in range(5):  # assuming a height of 5 for the pattern
        if i == 4:  # for the last row, print '*' in both columns
            print("*" + " " + "*")
        else:  # for other rows, print '*' in the first column and a space in the second column
            print("*" + " " + " ")

# Function to print pattern for W
def print_W():
    for i in range(5):  # assuming a height of 5 for the pattern
        if i == 4:  # for the last row, print '*' in both columns
            print("*" + "*" + "*")
        else:  # for other rows, print '*' in the first column and a space in the second column
            print("*" + " " + " ")

# Function to print pattern for X
def print_X():
    for i in range(5):  # assuming a height of 5 for the pattern
        if i == 2:  # for the middle row, print '*' in both columns
            print("*" + "*" + "*")
        else:  # for other rows, print '*' in the first column and a space in the second column
            print("*" + " " + " ")

# Function to print pattern for Y
def print_Y():
    for i in range(5):  # assuming a height of 5 for the pattern
        if i == 2:  # for the middle row, print '*' in both columns
            print("*" + "*" + "*")
        else:  # for other rows, print '*' in the first column and a space in the second column
            print("*" + " " + " ")

# Function to print pattern for Z
def print_Z():
    for i in range(5):  # assuming a height of 5 for the pattern
        if i == 0 or i == 4:  # for the first and last row, print '*' in both columns
            print("*" + "*" + "*")
        else:  # for other rows, print '*' in the first column and a space in the second column
            print("*" + " " + " ")
# Advanced Code 1: Decorator to measure execution time
import time
def measure_execution_time(func):
    # Define a wrapper function to calculate the execution time
    def wrapper(*args, **kwargs):
        # Record the start time
        start_time = time.time()
        # Call the original function
        result = func(*args, **kwargs)
        # Record the end time
        end_time = time.time()
        # Calculate the execution time
        print(f"Execution time: {end_time - start_time} seconds")
        # Return the result of the original function
        return result
    # Return the wrapper function
    return wrapper

# Example usage:
@measure_execution_time
def example_function():
    # Simulate some time-consuming task
    time.sleep(2)
    print("Example function executed")

example_function()

# Advanced Code 2: Generator to generate Fibonacci sequence
def fibonacci(n):
    # Initialize the first two numbers in the sequence
    a, b = 0, 1
    # Generate the Fibonacci sequence up to the nth number
    for _ in range(n):
        # Yield the current number in the sequence
        yield a
        # Update the numbers for the next iteration
        a, b = b, a + b

# Example usage:
for num in fibonacci(10):
    print(num)

# Advanced Code 3: Class to represent a complex number
class ComplexNumber:
    # Initialize the complex number with real and imaginary parts
    def __init__(self, real, imaginary):
        self.real = real
        self.imaginary = imaginary

    # Define the addition operation for complex numbers
    def __add__(self, other):
        # Calculate the real and imaginary parts of the sum
        real = self.real + other.real
        imaginary = self.imaginary + other.imaginary
        # Return a new complex number representing the sum
        return ComplexNumber(real, imaginary)

    # Define the subtraction operation for complex numbers
    def __sub__(self, other):
        # Calculate the real and imaginary parts of the difference
        real = self.real - other.real
        imaginary = self.imaginary - other.imaginary
        # Return a new complex number representing the difference
        return ComplexNumber(real, imaginary)

    # Define the multiplication operation for complex numbers
    def __mul__(self, other):
        # Calculate the real and imaginary parts of the product
        real = self.real * other.real - self.imaginary * other.imaginary
        imaginary = self.real * other.imaginary + self.imaginary * other.real
        # Return a new complex number representing the product
        return ComplexNumber(real, imaginary)

    # Define the division operation for complex numbers
    def __truediv__(self, other):
        # Calculate the denominator
        denominator = other.real ** 2 + other.imaginary ** 2
        # Calculate the real and imaginary parts of the quotient
        real = (self.real * other.real + self.imaginary * other.imaginary) / denominator
        imaginary = (self.imaginary * other.real - self.real * other.imaginary) / denominator
        # Return a new complex number representing the quotient
        return ComplexNumber(real, imaginary)

# Example usage:
num1 = ComplexNumber(1, 2)
num2 = ComplexNumber(3, 4)
print((num1 + num2).real, (num1 + num2).imaginary)
print((num1 - num2).real, (num1 - num2).imaginary)
print((num1 * num2).real, (num1 * num2).imaginary)
print((num1 / num2).real, (num1 / num2).imaginary)

# Advanced Code 4: Function to calculate the greatest common divisor (GCD) using recursion
def gcd(a, b):
    # Base case: if b is 0, the GCD is a
    if b == 0:
        return a
    # Recursive case: calculate the GCD of b and the remainder of a divided by b
    else:
        return gcd(b, a % b)

# Example usage:
print(gcd(48, 18))

# Advanced Code 5: Lambda function to sort a list of dictionaries by a specific key
sort_dict_list = lambda dict_list, key: sorted(dict_list, key=lambda x: x[key])

# Example usage:
dict_list = [{'name': 'John', 'age': 25}, {'name': 'Alice', 'age': 30}, {'name': 'Bob', 'age': 20}]
sorted_list = sort_dict_list(dict_list, 'age')
print(sorted_list)

# Advanced Code 6: Map function to square all numbers in a list
square_numbers = list(map(lambda x: x ** 2, [1, 2, 3, 4, 5]))

# Example usage:
print(square_numbers)

# Advanced Code 7: Filter function to get all even numbers from a list
even_numbers = list(filter(lambda x: x % 2 == 0, [1, 2, 3, 4, 5]))

# Example usage:
print(even_numbers)

# Advanced Code 8: Reduce function to calculate the sum of all numbers in a list
from functools import reduce
sum_numbers = reduce(lambda x, y: x + y, [1, 2, 3, 4, 5])

# Example usage:
print(sum_numbers)

# Advanced Code 9: Async function to perform concurrent tasks
import asyncio
async def concurrent_tasks():
    # Use asyncio.gather to run multiple tasks concurrently
    await asyncio.gather(task1(), task2(), task3())

async def task1():
    # Simulate some time-consuming task
    await asyncio.sleep(1)
    print("Task 1 finished")

async def task2():
    # Simulate some time-consuming task
    await asyncio.sleep(2)
    print("Task 2 finished")

async def task3():
    # Simulate some time-consuming task
    await asyncio.sleep(3)
    print("Task 3 finished")

# Example usage:
asyncio.run(concurrent_tasks())

# Advanced Code 10: Metaclass to create a singleton class
class SingletonMeta(type):
    # Dictionary to store the instances of the classes
    _instances = {}

    # Override the __call__ method to create a singleton instance
    def __call__(cls, *args, **kwargs):
        # Check if an instance already exists
        if cls not in cls._instances:
            # Create a new instance if it doesn't exist
            cls._instances[cls] = super(SingletonMeta, cls).__call__(*args, **kwargs)
        # Return the existing or newly created instance
        return cls._instances[cls]

class SingletonClass(metaclass=SingletonMeta):
    pass

# Example usage:
obj1 = SingletonClass()
obj2 = SingletonClass()
print(obj1 is obj2)  # Output: True