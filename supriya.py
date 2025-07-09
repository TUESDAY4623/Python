# i = int(input("Enter a number: "))
# # for loop example
# for i in range(10):
#     print(i)

# #while loop example
# i = int(input("Enter a number: "))
# while i<10:
#     print(i)
#     i+=1


# #write a program to check that which is year is a leap year
# year = int(input("Enter a year: "))
# if year%4==0:
#     print("This is a leap year")
#     if year%100==0:
#         print("This is a century year")
#         if year%400==0:
#             print("This is a leap year")
#         else:
#             print("This is not a leap year")
#     else:
#         print("This is not a century year")
# else:
#     print("This is not a leap year")






#write a program to CHECK THE largest number in 4 numbers

# Alternative shorter method using max() function
# num1 = float(input("Enter first number: "))
# num2 = float(input("Enter second number: "))
# num3 = float(input("Enter third number: "))
# num4 = float(input("Enter fourth number: "))

# largest = max(num1, num2, num3, num4)
# smallest = min(num1, num2, num3, num4)
# average = (num1 + num2 + num3 + num4) / 4

# print(f"The largest number is: {largest}")
# print(f"The smallest number is: {smallest}")
# print(f"The average number is: {average}")

#write a program to amke fibonacci series for n terms
# n = int(input("Enter the number of terms: "))
# a, b = 0, 1
# for i in range(n):
#     print(a, end=" ")
#     a, b = b, a + b

# i = 4
# for i in range(5):
#     if i==4:
#         break
#     print(i)



# num = int(input("Enter a number: "))
# x = num
# #ileratble 10 times from 1 to 100
# for i in range(1,101):
#     num = x    
#     num = num*i
#     print(num)



#write a program to print sum of n natural number
# Program to find sum of n natural numbers
# n = int(input("Enter a number tak ka sum nikalna hai: "))
# sum = 0

# # Loop chalao 1 se n tak
# for i in range(1, n+1):
#     sum += i

# print(f"1 se {n} tak ke natural numbers ka sum hai: {sum}")

# x = int(input("enter the starting number: "))
# y = int(input("enter the ending number: "))

# for i in range(x, y + 1):
#     if i > 1:
#         for j in range(2, i):
#             if i % j == 0:
#                 break
#         else:
#             print(i)




