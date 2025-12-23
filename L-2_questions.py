# Question 1: Print Numbers from a to b
# Write a function to print all numbers from a to b using a loop.

# Sample Input:
# a = 1, b = 5
# Sample Output:

# 1
# 2
# 3
# 4
# 5

# a = int(input("Enter a value= "))
# b = int(input("Enter b value= "))
# for i in range(a,b+1):
#     print(i)

# def start_to_end(a,b):
#     for i in range(a,b+1):
#         print(i)
# a = int(input("Enter a value= "))
# b = int(input("Enter b value= "))
# start_to_end(a,b)



# Question 2: Print Numbers in Reverse (b to a)
# Write a function to print all numbers from b to a in reverse order using a loop.

# Sample Input:
# b = 10, a = 5

# Sample Output:
# 10
# 9
# 8
# 7
# 6
# 5

# b = int(input("Enter b value= "))
# a = int(input("Enter a value= "))
# for i in range(b,a-1,-1):
#     print(i)


# def reverse(b,a):
#     for i in range(b,a-1,-1):
#         print(i)
# b = int(input("Enter b value= "))
# a = int(input("Enter a value= "))
# reverse(b,a)



# Question 3: Print Even Numbers Between a and b
# Write a function to print all even numbers between a and b using a loop.

# Sample Input:
# a = 1, b = 10

# Sample Output:
# 2
# 4
# 6
# 8
# 10

# a = int(input("Enter a value= "))
# b = int(input("Enter b value= "))
# for i in range(a,b+1):
#     if i % 2 == 0:
#         print(i)

# def even_numbers(a,b):
#     for i in range(a,b+1):
#         if i % 2 == 0:
#             print(i)
# a = int(input("Enter a value= "))
# b = int(input("Enter b value= "))
# even_numbers(a,b)


# Question 4: Multiplication Table
# You are given a number N, you need to print its multiplication table.
# Sample Input:
# N = 5
# Sample Output:
# 5 10 15 20 25 30 35 40 45 50

# n = int(input("Enter n value= "))
# for i in range(1,10+1):
#     print(i*n)

# def multiplication(n):
#     for i in range(1,10+1):
#         print(i*n)
# n = int(input("Enter the n value= "))
# multiplication(n)

# n = int(input("Enter n value= "))
# for i in range(1,16+1):
#     print(i,"x",n,"=", n*i)



# Question 5: Print Numbers from x to 0
# Given a number x, print the numbers from x to 0 in decreasing order.
# Sample Input:
# x = 10
# Sample Output:
# 10
# 9
# 8
# 7
# 6
# 5
# 4
# 3
# 2
# 1
# 0


# n = int(input("Enter n value= "))
# for i in range(n,-1,-1):
#     print(i)

# def reverse(n):
#     for i in range(n,-1,-1):
#         print(i)
# n = int(input("Enter n value= "))
# reverse(n)


# Question 6: Print Numbers Based on Sign
# Write a Python function printNumbers(n) that behaves differently based on whether the number is positive, negative, or zero:
# If n is positive, print numbers from n-1 down to 0
# If n is negative, print numbers from n up to 0
# If n is 0, print "already Zero"

# Sample Input 1:
# n = 5
# Sample Output 1:
# 4 3 2 1 0
# Sample Input 2:
# n = -3
# Sample Output 2:
# -3 -2 -1 0

# n = int(input("Enter n value= "))
# if n > 0:
#     for i in range(n-1,-1,-1):
#         print(i)
# elif n < 0:
#     for i in range(n,0+1):
#         print(i)
# else:
#     print("already zero")

# def p_n_zero(n):
#     if n > 0:
#         for i in range(n-1,-1,-1):
#             print(i)
#     elif n < 0:
#         for i in range(n,0+1):
#             print(i)
#     else:
#         print("already zero")
# n = int(input("Enter n value= "))
# p_n_zero(n)


# Question 7: Even Odd Game
# You are given a number n.

# If n is odd, print "You"
# If n is even, print "Friend"

# Sample Input:
# n = 5
# Sample Output:
# You

# n = int(input("Enter n value= "))
# if n % 2 == 1:
#     print("You")
# if n % 2 == 0:
#     print("Friend")

# def o_e(n):
#     if n % 2 == 1:
#         print("You")
#     if n % 2 == 0:
#         print("Friend")
# n = int(input("Enter n value= "))
# o_e(n)

# Question 8: Leap Year Checker
# Given a year A, check if it is a leap year.
# Rules for Leap Year:
# Divisible by 4 AND
# Not divisible by 100 UNLESS divisible by 400
# Sample Input:
# 2020
# Sample Output:
# Y

# n = int(input("Enter n value= "))
# if ((n % 4 == 0 and n % 100 != 0) or n % 400 == 0):
#     print("Yes")
# else:
#     print("No")

# def Leap_Year(n):
#     if ((n % 4 == 0 and n % 100 != 0) or n % 400 != 0):
#         print("Yes")
#     else:
#         print("No")
# n = int(input("Enter n value= "))
# Leap_Year(n)


# Question 9: Sum of Even Numbers Between a and b
# Given two integers a and b, print the sum of all even numbers between a and b (inclusive).

# Sample Input:
# a = 5, b = 10

# Sample Output:
# 24
# Explanation: Even numbers → 6, 8, 10, Sum → 24


# a = int(input("Enter a value= "))
# b = int(input("Enter b value= "))
# sum = 0
# for i in range(a,b+1):
#     if i % 2 == 0:
#         sum = sum + i
# print(sum)

# def sum_even(a,b):
#     sum = 0
#     for i in range(a,b+1):
#         if i % 2 == 0:
#             sum = sum + i
#     print(sum)
# a = int(input("Enter a value= "))
# b = int(input("Enter b value= "))
# sum_even(a,b)


# Question 10: Shipping Cost Calculator
# Calculate shipping cost based on weight.

# Rules:
# Weight ≤ 5 kg → cost = $10
# Weight > 5 kg and ≤ 20 kg → cost = $20
# Weight > 20 kg → cost = $50
# Add 5% tax to the final amount
# Sample Input:
# Weight = 15
# Sample Output:
# 21.0

# weight = float(input("Enter the weight= "))

# if weight <= 5:
#     cost = 10
# elif weight <= 20:
#     cost = 20
# else:
#     cost = 50
# final_amt = cost + (cost * 0.05)
# print(final_amt)


# def w_amt(weight):
#     if weight <= 5:
#         cost = 10
#     elif weight <= 20:
#         cost = 20
#     else:
#         weight = 50
#     final_amt = cost + (cost * 0.05)
#     print(final_amt)

# weight = float(input("Enter the weight= "))
# w_amt(weight)



# Question 11: Anna University Grading System
# Given student marks, print the grade.
# Marks
# Grade
# 100
# S
# 90–99
# A
# 80–89
# B
# 70–79
# C
# 60–69
# D
# 50–59
# E
# <50
# F

# If marks > 100 → print "Invalid input"
# Sample Input:
# 95
# Sample Output:
# A



# marks = int(input("Enter the marks= "))
# if marks == 100:
#     print("S")
# elif marks > 90 and marks <= 99:
#     print("A")
# elif marks > 80 and marks <= 89:
#     print("B")
# elif marks > 70 and marks <= 79:
#     print("C")
# elif marks > 60 and marks <= 69:
#     print("D")
# elif marks > 50 and marks <= 59:
#     print("E")
# elif marks < 50:
#     print("F")
# else:
#     print("Invalid Input")


# def grade(marks):
#     if marks == 100:
#         print("S")
#     elif marks > 90 and marks <= 99:
#         print("A")
#     elif marks > 80 and marks <= 89:
#         print("B")
#     elif marks > 70 and marks <= 79:
#         print("C")
#     elif marks > 60 and marks <= 69:
#         print("D")
#     elif marks > 50 and marks <= 59:
#         print("E")
#     elif marks < 50:
#         print("F")
#     else:
#         print("Invalid Input")
# marks = int(input("Enter the marks= "))
# grade(marks)


# Question 12: Food Delivery Billing Software
# Compute the customer's bill.
# Price List:
# Pizza (P) → ₹200
# Burger (B) → ₹100
# Sandwich (S) → ₹50
# Delivery charge → 5% of total amount
# Sample Input:
# Food type: P
# Quantity: 2
# Sample Output:
# 420.0
# Explanation: 2 pizzas = 400, + 5% delivery = 420

# n = str(input("Enter the food type= "))
# m = int(input("Enter the quantity= "))
# if n == "P":
#     price = 200
# elif n == "B":
#     price = 100
# elif n == "S":
#     price = 50
# else:
#     print("Invalid Input")
# a = price * m
# b = a * 0.05
# total = a + b
# print(total)


# def Pizz_Bur_Sand(n,m):
#     if n == "P":
#         price = 200
#     elif n == "B":
#         price = 100
#     elif n == "S":
#         price = 50
#     else:
#         print("Invalid Input")
#     a = price * m
#     b = a * 0.05
#     total = a + b
#     return total
# n = str(input("Enter food type= "))
# m = int(input("Enter the quantity= "))
# print(Pizz_Bur_Sand(a,b))


# Question 13: Sum of Digits (Odd or Even)
# Given a positive number (maximum 4 digits), determine if the sum of digits is odd or not.
# Sample Input:
# 1234
# Sample Output:
# even
# Explanation: 1+2+3+4 = 10 (even)



# n = input("Enter n value= ")
# total = 0
# for x in n:
#     total = total + int(x)
# if total % 2 == 0:
#     print("Even")
# else:
#     print("Odd")


# def s_odd(n):
#     total = 0
#     for x in n:
#         total = total + int(x)
#     if total % 2 == 0:
#         print("Even")
#     else:
#         print("Odd")
# n = input("Enter the n value= ")
# s_odd(n)



# **Question 14: Pattern with # and ***
# Given two numbers n and m (n > m), print a pattern where first (n-m) characters are # and next m characters are *

# Sample Input:
# n = 5, m = 3

# Sample Output:
# ##***

# n = int(input("Enter n value= "))
# m = int(input("Enter m value= "))
# result = "#" * (n-m) + "*" * m
# print(result)


# def pattern(n,m):
#     result = "#" * (n-m) + "*" * m
#     print(result)
# n = int(input("Enter n value= "))
# m = int(input("Enter m value= "))
# pattern(n,m)



# Books = [98, 75, 60, 50, 40, 25]
# NewBook = 55
# b = -1
# for i in range(len(books)):
#     if Books[i] < NewBook:
#         i+=1
#         print(i)
#         break
#     else:
#         print(b)




# books = [98, 75, 60, 50, 40, 25]
# newbooks = 55
# b = -1

# for i in range(len(books)):
#     if books[i] < newbooks:
#         print(i + 1)
#         break
# else:
#     print(b)


# b = [98, 75, 60, 50, 40, 25]
# n_b = 55
# b = -1
# for i in range(len(b)):
#     if b[i] < n_b:
#         print(i+1)
#         break
#     else:
#         print(b)


# Question 15: Superstar Rajinikanth
# For numbers from 1 to N:
# If divisible by 2, print "Superstar"
# If divisible by 7, print "Rajinikanth"
# If divisible by both 2 and 7, print "Superstar Rajinikanth"
# Otherwise, print the number itself
# Sample Input:
# N = 20
# Sample Output:
# 1
# Superstar
# 3
# Superstar
# 5
# Superstar
# Rajinikanth
# Superstar
# 9
# Superstar
# 11
# Superstar
# 13
# Superstar Rajinikanth
# 15
# Superstar
# 17
# Superstar
# 19
# Superstar

# n = int(input("Enter the n value= "))
# if n % 2 == 0:
#     print("Superstar")
# elif n % 7 == 0:
#     print("Rajinikanth")
# elif n%2==0 and n%7==0:
#     print("Superstar Rajinikanth")
# else:
#     print("Invalid Input")







 

