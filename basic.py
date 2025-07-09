# import math

# def is_valid_triangle(a, b, c):
#     # Check if triangle is valid using triangle inequality theorem
#     if (a + b > c) and (b + c > a) and (a + c > b):
#         return True
#     return False

# list = [1,2,3,4,5,6,7,8,9,10]
# print(list)
# print(list[0],"a")    
# print(list[1],"b")
# print(list[2],"c")
# print(list[4],"d")
# print(list[1:5],"e")
# print(list[-1],"f")
# print(list[-5:-1],"g")
# print(list[:5],"h")
# print(list[3:],"i")
# print(list[1:8:2],"j")


#arthemetic operators
# a = 10
# b = 2
# print(a+b)#addition
# print(a-b)#subtraction
# print(a*b)#multiplication
# print(a/b)#division
# print(a%b)#modulus
# print(a//b)#floor division
# print(a**b)#exponentiation

# #comparison operators
# a = 10
# b = 2
# print(a==b)#equal to
# print(a!=b)#not equal to
# print(a>b)#greater than
# print(a<b)#less than    
# print(a>=b)#greater than or equal to
# print(a<=b)#less than or equal to

# #logical operators
# a = 10
# b = 2
# print(a==b and a!=b)#and
# print(a==b or a!=b)#or
# print(not(a==b and a!=b))#not

# #assignment operators
# a = 10
# b = 2
# print(a)
# a+=b#addition
# print(a)
# a-=b#subtraction
# print(a)
# a*=b#multiplication
# print(a)
# a/=b#division
# print(a)
# a%=b#modulus
# print(a)
# a//=b#floor division
# print(a)
# a**=b#exponentiation
# print(a)

# #identity operators
# a = 10
# b = 2
# print(a is b)#is
# print(a is not b)#is not

# #membership operators
# list = [1,2,3,4,5,6,7,8,9,10]
# print(1 in list)
# print(11 in list)
# print(1 not in list)
# print(11 not in list)

# #bitwise operators
# a = 10
# b = 2
# print(a&b)#and
# print(a|b)#or
# print(a^b)#xor
# print(~a)#not
# print(a<<b)#left shift
# print(a>>b)#right shift

# #ternary operator
# a = 10
# b = 2
# print(a if a>b else b)#output

#input


# a = 5  # (binary: 0101)
# b = 3  # (binary: 0011)
# result = a & b  # (binary: 0001, decimal: 1)


# a = 5  # (binary: 0101)
# b = 3  # (binary: 0011)
# result = a | b  # (binary: 0111, decimal: 7)

# a = 5  # (binary: 0101)
# b = 3  # (binary: 0011)
# result = a ^ b  # (binary: 0110, decimal: 6)

# a = int(input("enter number")) # (binary: 0101)
# result = ~a  # (binary: 1010, decimal: -6)
# print(result)
# print(bin(result))  

# a = 5
# b = 3
# b += a # b = b + a
# print (b)



# num1 = float(input("Enter first number: "))
# num2 = float(input("Enter second number: "))
# num3 = float(input("Enter third number: "))
# sum = num1 + num2 + num3
# print("the sum of %0.3f and %0.3f is %0.3f"%(num1,num2,sum))




# #calculate the area of a regular triangle
# import math
# a = float(input("Enter the side length of the triangle: "))
# b = float(input("Enter the side length of the triangle: "))
# c = float(input("Enter the side length of the triangle: "))

# if is_valid_triangle(a, b, c):
#     s = (a + b + c) / 2
#     area = math.sqrt(s * (s-a) * (s-b) * (s-c))
#     print("The area of the triangle is: %.2f" % area)
# else:
#     print("Error: These side lengths cannot form a triangle!")
#     print("Remember: Sum of any two sides must be greater than the third side.")



# write a python program to solve a quadratic equation
# import cmath

# a = float(input("Enter the value of a: "))
# b = float(input("Enter the value of b: "))
# c = float(input("Enter the value of c: "))
# # # calculate the discriminant

# d = (b**2) - (4*a*c)
# # find two solutions
# if(d>0):
#     sol1 = (-b-cmath.sqrt(d))/(2*a)
#     sol2 = (-b+cmath.sqrt(d))/(2*a)
#     print('The solution are {0} and {1}'.format(sol1,sol2))
# else:
#     print("The equation has no real solution")



# # example of a slicing
# a = "python"
# print(a[0],)
# print(a[1],)
# print(a[2],)
# print(a[0:5],)
# print(a[-1],)
# print(a[-5:-1],)
# print(a[:5],) 
# print(a[3:],) #slicing
# print(a[1:8:2],) #slicing with step
# print(a[::-1],) #reverse the string



# # write a program to swap two variable
# a = 10
# b = 20
# print("Before swapping\na =", a, "\nb =", b)
# a,b = b,a
# print("After swapping\na =", a, "\nb =", b)

# # write a program to swap two variable using a temporary variable
# a = 10
# b = 20
# print("Before swapping\na =", a, "\nb =", b)
# temp = a
# a = b
# b = temp
# print("After swapping\na =", a, "\nb =", b)




# # write a program to convert kilometer to miles
# a = float(input("Enter the value of a: "))
# b = a * 0.621371
# print("The value of a in miles is: ", b)

# #write a program second to days
# a = float(input("Enter the value of a: "))
# b = a * 0.00273973
# print("The value of a in days is: ", b) 

# #write a program to convert days to seconds
# a = float(input("Enter the value of a: "))
# b = a * 86400
# print("The value of a in seconds is: ", b)   

# #write a program to convert seconds to days
# a = float(input("Enter the value of a: "))
# b = a * 0.00273973
# print("The value of a in days is: ", b)  

# #write a program to convert days to hours
# a = float(input("Enter the value of a: "))
# b = a * 24
# print("The value of a in hours is: ", b)      

# #write a program to convert hours to seconds
# a = float(input("Enter the value of a: "))
# b = a * 3600
# print("The value of a in seconds is: ", b)      

# print("Welcome to the Python program!")

# Simple Interest Calculator Program

# # User se principal amount, rate, aur time input lenge
# principal = float(input("Principal amount enter karein: "))
# rate = float(input("Interest rate (in %) enter karein: "))
# time = float(input("Time (in years) enter karein: "))

# # Simple Interest formula use karenge
# simple_interest = (principal * rate * time) / 100

# # Result print karenge
# print(f"Simple Interest: {simple_interest}")
# print(f"Total Amount: {principal + simple_interest}")

# def perform_operation():
#     operation = input('''
# Please type in the math operation you would like to complete:
# + for addition
# - for subtraction
# * for multiplication
# / for division
# % for modulus
# ** for exponentiation
# ''')
#     number_1 = int(input('Enter your first number: '))
#     number_2 = int(input('Enter your second number: '))
#     if operation == '+':
#         print('{} + {} = '.format(number_1, number_2))
#         print(number_1 + number_2)
#     elif operation == '-':
#         print('{} - {} = '.format(number_1, number_2))
#         print(number_1 - number_2)
#     elif operation == '*':
#         print('{} * {} = '.format(number_1, number_2))
#         print(number_1 * number_2)
#     elif operation == '/':
#         print('{} / {} = '.format(number_1, number_2))
#         print(number_1 / number_2)
#     elif operation == '%':
#         print('{} % {} = '.format(number_1, number_2))
#         print(number_1 % number_2)
#     elif operation == '**':
#         print('{} ** {} = '.format(number_1, number_2))
#         print(number_1 ** number_2)
#     else:
#         print('You have not typed a valid operator, please run the program again.')

# perform_operation()



# # 4 numbers input lenge
# num1 = float(input("Enter First number: "))
# num2 = float(input("Enter Second number: "))
# num3 = float(input("Enter Third number:"))
# num4 = float(input("Enter Fourth number:"))

# # Sabse bada number find karenge using if-else
# if num1 > num2 and num1 > num3 and num1 > num4:
#     largest = num1
# elif num2 > num1 and num2 > num3 and num2 > num4:
#     largest = num2
# elif num3 > num1 and num3 > num2 and num3 > num4:
#     largest = num3
# else:
#     largest = num4

# # Result print karenge
# print(f"The largest number is: {largest}")



# username = input("Enter your username: ")
# password = input("Enter your password: ")

# correct_username = "admin"
# correct_password = "password123"


# if username == correct_username and password == correct_password:
#     print("Login successful!")
# else:
#     print("Incorrect username or password.")


# # Ek program likho jo user se ek list input le aur us list ke numbers ka sum print kare.
# def sum_of_list_numbers():
#     # User se list input lete hain.
#     user_input = input("Enter a list of numbers separated by space: ")
#     # Input ko list mein convert karte hain.
#     numbers_list = [int(num) for num in user_input.split()]
#     # List ke numbers ka sum calculate karte hain.
#     sum_of_numbers = sum(numbers_list)
#     # Sum print karte hain.
#     print(f"The sum of the numbers in the list is: {sum_of_numbers}")

# # Function ko call karte hain.
# sum_of_list_numbers()



# Ek program likho jo user se ek list input le aur us list ke numbers ka sum print kare.
def list_operations():
    # User se list input lete hain.
    user_input = input("Enter a list of numbers separated by space: ")
    # Input ko list mein convert karte hain.
    numbers_list = [int(num) for num in user_input.split()]
    
    # Index method use karte hain.
    index_of_first_element = numbers_list.index(numbers_list[0])
    print(f"First element ka index hai: {index_of_first_element}")
    
    # Insert method use karte hain.
    numbers_list.insert(0, 0)  # List ke starting mein 0 insert karte hain.
    print(f"List mein 0 insert kiya gaya hai: {numbers_list}")
    
    # Pop method use karte hain.
    popped_element = numbers_list.pop()  # List ke last element ko remove karte hain.
    print(f"Remove kiya gaya element hai: {popped_element}")
    
    # Remove method use karte hain.
    numbers_list.remove(0)  # List se 0 ko remove karte hain.
    print(f"List se 0 remove kiya gaya hai: {numbers_list}")
    
    # Reverse method use karte hain.
    numbers_list.reverse()  # List ko reverse karte hain.
    print(f"List ko reverse kiya gaya hai: {numbers_list}")
    
    # Sort method use karte hain.
    numbers_list.sort()  # List ko sort karte hain.
    print(f"List ko sort kiya gaya hai: {numbers_list}")

# Function ko call karte hain.
list_operations()



def list(x,y):
    # Function to add two numbers and return the sum
    sum = x + y
    return sum
x = 5
y = 10
z = list(x,y)
print(z)

