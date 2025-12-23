# LEVEL 3 QUESTIONS
# Question 1: Odd and Even Characters
# Given a string S, print 2 strings - first containing all characters in odd positions and second containing all characters in even positions.
# Sample Input:
# S = "PYTHON"
# Sample Output:
# "PTO", "YHN"

# n = "Python"
# for i in range(len(n)1,-1,2):
#     print(n[i],end="")

# n = "PYTHON"
# for i in range(len(n)1,-1,2):


# n = "PYTHON"
# even = ""
# odd = ""
# for i in range(len(n)):
#     if i % 2 == 0:
#         even = even + n[i]
#     else:
#         odd = odd + n[i]
# print(even)
# print(odd)


# def three_even_odd(n):
#     even = ""
#     odd = ""
#     for i in range(len(n)):
#         if i % 2 == 0:
#             even = even + n[i]
#         else:
#             odd = odd + n[i]
#     print(even)
#     print(odd)
# n = input("Enter n value= ")
# three_even_odd(n)


# Question 2: RTO Engine Number
# The car's engine number is the sum of last four digits in its registration number plate.

# Sample Input:
# TN10AB1234

# Sample Output:
# 10
# Explanation: 1+2+3+4 = 10

# n = input("Enter n value= ")
# sum = 0
# for i in range(len(n)-1, len(n)-5, -1):
#     sum = sum + int(n[i])
# print(sum)


# def tn_number(n):
#     total = 0
#     for i in range(len(n)-1, len(n)-5, -1):
#         total = total + int(n[i])
#     print(total)
# n = input("Enter n value= ")
# tn_number(n)


# count=0
# count1=0
# count2=0
# n = str(input("Enter n value= "))
# for i in n:
#     if i in "abcdefghijklmnopqrstuvwxyz":
#         count=count+1
#     elif i in "1234567890" :
#         count1=count1+1
#     else:
#         count2=count2+1
# print("Letters:",count)
# print("Digits:",count1)
# print("Special Symbols:",count2)



# count = 0
# count1 = 0
# count2 = 0
# n = str(input("Enter n value= "))
# for i in n:
#     if i in "abcdefghijklmnopqrstuvwxyz":
#         count = count + 1
#     elif i in "1234567890":
#         count1 = count1 + 1
#     else:
#         count2 = count + 1
# print("Letter->",count)
# print("Digits->",count1)
# print("Special Symbols->",count2)

# def Letter_Digits_Special_symbols(n):
#     count1 = 0
#     count2 = 0
#     count3 = 0
#     for i in n:
#         if i in "abcdefghijklmnopqrstuvwxyz":
#             count1 = count1 + 1
#         elif i in "1234567890":
#             count2 = count2 + 1
#         else:
#             count3 = count3 + 1
#     print("Letter", count1)
#     print("Digits", count2)
#     print("Special Symbols", count3)
# n = input("Enter the n value= ")
# Letter_Digits_Special_symbols(n)


# Question - 1
# -------------
# n = [10,20,30,40,50]
# v = 3
# b = []
# a = len(n) - v
# for i in range(a):
#     b.append(n[i])
# print(b)

 



# Question - 2
# -------------

# n = [1,2,3,4,5,6,7,8]
# min = n[0]
# max = n[0]
# for i in range(len(n)):
#     if n[i] < min:
#         min = n[i]
# for i in range(len(n)):
#     if n[i] > max:
#         max = n[i]
# a = max - min
# print(a)


# Question - 3
# ------------

# n = [1,2,3,4,5]
# b = 0

# for i in range(len(n)-1):
#     b = b + n[i] + n[i+1] 
# print(b)
    
    
# Question 4: Merge Two Strings

# Given two strings s1 and s2, create a new string s3 made of the first char of s1, then the last char of s2, next the second char of s1 and second last char of s2, and so on.

# Sample Input:
    
# s1 = "Abc", s2 = "Xyz"

# Sample Output:
    
# AzbycX


# s1 = "Abc"
# s2 = "Xyz"
# n = s1,s2
# for i in range(len(n)):
#     a = s1[0] + s2[2] + s1[1] + s2[1] + s1[2] + s2[0]
# print(a)


# s1 = "Abc"
# s2 = "Xyz"
# result = ""

# for i in range(len(s1)):
#     result = result + s1[i] + s2[i]

# print(result)


# Question 5: Product of Array Except Self
# Create a new array where each element out[i] is the product of all numbers in A except the one at position i.

# Sample Input:
# A = [1, 2, 3, 4]

# Sample Output:
# [24, 12, 8, 6]


# n = [1, 2, 3, 4]
# b = []
# m = 1
# for i in range(1,len(n)):
#     m = m * n[i]
# b.append(m)
# m = 1
# for i in n:
#     if i != 2: 
#         m = m * i

# b.append(m)
# m = 1
# for i in n:
#     if i != 3:
#         m = m * i
# b.append(m)

# m = 1
# for i in n:
#     if i != 4:
#         m = m * i
# b.append(m)
# print(b)



# Question 6: Print Numbers Before Zero

# Given a list of N elements, if the number '0' occurs, print the preceding numbers until the '0'. If there are no zeros, print "No Zeroes".

# Sample Input:
# [1, 1, 1, 0, 1, 0, 1, 1, 0, 1]

# Sample Output:
# [1, 1, 1]

# n = [1,1,1,0,1,0,1,1,0,1]
# b = []

# for i in range(len(n)):
#     if n[i] != 0:
#         b.append(n[i])
# print(b) 



# Question 7: Difference of Indices
# Print the difference of indices of largest and smallest number in an array.
# Sample Input:
# [1, 6, 4, 0, 3]
# Sample Output:
# -2
# Explanation: max=6 (index 1), min=0 (index 3), difference = 1-3 = -2


# n = [1, 6, 4, 0, 3]
# n1 = n[0]
# n2 = n[3]
# for i in range(0,len(n),3):
    
    
# n = [1, 6, 4, 0, 3]
# max_value = max(n)
# max_index = n.index(max_value)

# min_value = min(n)
# min_index = n.index(min_value)

# diff = max_index - min_index
# print(diff)

# n = [1, 6, 4, 0, 3]
# max_value = max(n)
# max_index = n.index(max_value)

# min_value = min(n)
# min_index = n.index(min_value)

# diff = max_index - min_index
# print(diff)


# Question 8: Largest Consecutive Sum
# Find the largest sum that can be made by adding two consecutive numbers in the list.
# Sample Input:
# [1, 5, 6, 8, 3]
# Sample Output:
# 14

# model -1
# n = [1, 5, 6, 8, 3]
# n1 = n[2] + n[3]
# print(n1)

# model -2
# n = [1, 5, 6, 8, 3]
# n1 = 0
# for i in range(len(n)):
#     n1 = n[2] + n[3]
# print(n1)


# Question 9: Valid Month in Date
# Given a date in String Format, find the month. If the month number is valid (1-12), print "YES" else "NO".

# Sample Input:
# 03/12/1997

# Sample Output:
# Yes


# n = "1234567890"
# for i in range(len(date)):
#     if (date[3] == "0" and   "1" <=  date[4] <= "9")  or (date[3] == "1" and   "0" <=  date[4] <= "2"):
#         print("Yes")
#     else:
#         print("No")
        
        
# s="na/ga/ar/ju/n"
# list=[]
# str=""
# for i in range(0,len(s)):
#     if s[i] != "/": 
#         str=str+s[i]
#     else:
#         list.append(str)
#         str=""
# list.append(str)

# print(list)
  
  
# date = "03/12/1997"
# l = date.split("/")
# m = int(l[1])

# if 1 <= m <= 12:
#     print("Yes")
# else:
#     print("No")
    
    
# n = [1,2,3,4,5,6]
# min = n[0]
# max = n[0]
# # max = n[0]
# for i in range(len(n)):
#     if n[i] < min:
#         min = n[i]
# print(min)
# for i in range(len(n)):
#     if n[i] > max:
#         max = n[i]
# print(max)
       




# cities = ["madurai", "chennai", "Ramanathapuram", "selam", "villuppuram"]
# summer = [40, 30, 28, 38, 20]
# winter = [29.8, 23.5, 26, 19, 30]
# monsoon = [30, 46, 24, 23.9, 45]

# season = "monsoon"
# max_value = 0
# max_index = 0 
      
# if season == "winter":
#     for i in range(len(winter)):
#         if winter[i] > max_value:
#             max_value = winter[i]
#             max_index = i

# if season == "summer":
#     for i in range(len(summer)):
#         if summer[i] > max_value:
#             max_value = summer[i]
#             max_index = i

# if season == "monsoon":
#     for i in range(len(monsoon)):
#         if monsoon[i] > max_value:
#             max_value = monsoon[i]
#             max_index = i
        
# print(cities[max_index])



# Question 10: Letters and Sum of Digits
# Print all characters excluding digits, then print the sum of all digits.

# Sample Input:
# abc123

# Sample Output:
# abc6

# Explanation: Letters: abc, Sum of digits: 1+2+3=6


# n = "abc123"
# sum = 0
# for i in range(1,len(n),4):
#     sum = sum + i
# print(sum)




# n = "abc123"
# letter = ""
# sum = 0
# for i in n:
#     if "0" <= i <= "9":
#         sum = sum + int(i)
#     else:
#         letter = letter + i
# print(letter + str(sum))



# Question 11: Remove Duplicate Characters
# Retain each character only once, regardless of how many times it occurs.

# Sample Input:
# aabbaa

# Sample Output:
# ab



# letter = "abadaaddffghghiinop"
# result = ''.join(dict.fromkeys(letter))
# print(result)



# # python -> y h n
# python -> n h y

# n = "python-nagaarjun"
# r1 = ""
# for i in range(1,len(n), 2):
#     r1 = r1 + n[i]
# print(r1)


# n = "python-nagaarjun"
# r2 = ""
# for i in range(len(n)-1,-1, -2):
#     r2 = r2 + n[i]
# print(r2)


# t = r1 + r2
# print(t.count("n"))
# print(t.count("y"))
# print(t.count("h"))


# n = "python"
# a = []
# for i in n:
#     a.append(i)
# temp = a[0]
# a[0]=a[-1]
# a[-1]=temp
# rev=''
# for i in a:
#     rev=rev+i
# print(rev)


# n = "python"
# rev = n[-1] + n[1:-1] + n[0]
# print(rev)


# Question 13: Lucky List
# Check if for every element nums[i], the product nums[i] * i is also present in the array. (Exception: last element doesn't need check)

# Sample Input:
# [0, 1, 2, 4]

# Sample Output:
# Lucky list

# Explanation: 00=0 (present), 11=1 (present), 2*2=4 (present)




# n = [0, 1, 2, 4]
# for i in range(len(n)-1):  # கடைசி number skip பண்ணுறோம் 
#     if n[i] * i not in n:
#         print("Not a lucky list")
#         break
# else:
#     print("Lucky List")




# Reverse the characters except the first and last characters in the string

# input = "python"

# output

# ohty

# the first and last characters in python is p and n we drop both and pring ohty


# w = "Python"
# e = ""
# for i in range(3,len(w),-1):
#     e = e + w[i]
# print(e)



# w = "python"
# middle = w[1:-1]   # ytho
# result = middle[::-1]  # ohty
# print(result)



# n = "Python"
# m = n[1:-1] 
# r = m[::-1]
# print(r)  


# def swap(n):
#     m = n[1:-1]
#     r = m[::-1]
#     print(r)
# n = "Python"
# swap(n)



# You are given 4 arrays

# students → Names of students

# maths → Marks scored in Mathematics

# physics → Marks scored in Physics

# chemistry → Marks scored in Chemistry

# Students count will be greater than one.
# Marks will be ranging from 0 to 100 both inclusive.
# No Two Student will be given with same mark in a given subject.
# You are also given an input:

# subject → a string that can be "maths", "physics", or "chemistry"
# Print the name of the student who scored the highest marks in the given subject.

# Example:
# If the subject input is invalid or if the subject input is empty , print "Invalid Subject".

# students = ["Arun", "Bala", "Cathy", "Divya"]
# maths     = [88, 92, 76, 90]
# physics   = [81, 89, 95, 70]
# chemistry = [90, 87, 85, 91]

# Input subject: physics
# Output: Cathy


                
# students = ["Nagaarjun", "Abi", "Saravanan", "Dhinesh"]
# maths = [90, 79, 60, 55]
# physics = [99, 54, 37, 50]
# chemistry = [98, 55, 60, 70]

# max_value = 0
# max_index = 0

# subject = "physics"

# if subject == "maths":
#     for i in range(len(maths)):
#         if maths[i] > max_value:
#             max_value = maths[i]
#             max_index = i

# elif subject == "physics":
#     for i in range(len(physics)):
#         if physics[i] > max_value:
#             max_value = physics[i]
#             max_index = i

# elif subject == "chemistry":
#     for i in range(len(chemistry)):
#         if chemistry[i] > max_value:
#             max_value = chemistry[i]
#             max_index = i
# else:
#     print("Invalid Subject")
#     exit()

# print(students[max_index])


# Given a word and remove all the vowels in it, print the remaining word.

# Sample Input: Apple 

# Output: ppl

# For example:

# Test	Result
# remove_vowels("Apple")
# ppl

# n = "Apple"
# v = "aeiouAEIOU"
# r = ""
# for i in n:
#     if i not in v:
#         r = r + i
# print(r)

# You are given:

# An array of integers


# Two numbers x and y


# Task
# Print the number (x or y) that appears more times in the array.

# Rules
# If x occurs more, print x


# If y occurs more, print y


# If both occur same

# number of times, print "Equal Frequency"

# Input

# arr = [5, 7, 5, 9, 7, 7, 3]

# x = 5

# y = 7

# Output: 7

# Explanation:

# 5 occurs → 2 times

# 7 occurs → 3 times

# So output is 7

# For example:

# Test	Result
# higher_frequency([5, 7, 5, 9, 7, 7, 3], 5, 7)
# 7


# n = [1,1,2,4,4,7,1,6,2,4]
# a = 4
# b = 2
# x_count = 0
# y_count = 0

# for i in n:
#     if i == a:
#         x_count = x_count + 1
#     if i == b:
#         y_count = y_count + 1
# if x_count == y_count:
#     print("Equal Frequancy")
# elif x_count > y_count:
#     print(a)
# else:
#     print(b)



# Question 14: Car Number Check in Parking Log
# Find how many times each car number from Check_List appeared in Entry_Log.

# Sample Input:
# Entry_Log = [101, 102, 102, 103, 104, 102, 105]
# Check_List = [102, 104, 106]

# Sample Output:
# [3, 1, "Not Found"]

# enter_log = [101, 102, 102, 103, 104, 102, 105]
# check_list = [102, 104, 106]
# result = []

# for i in check_list:
#     if i in enter_log:
#         result.append(enter_log.count(i))
#     else:
#         result.append("Not Found")
# print(result)

# e = [1, 2, 3, 2, 1, 3, 4, 5, 9] 
# c = [1, 4, 0]
# r = []

# for i in c:
#     if i in e:
#         r.append(e.count(i))
#     else:
#         r.append("Not Found")
# print(r)




# n = "The quick brown fox jumps over the lazy dog"
# n = n.lower()
# l = "abcdefghijklmnopqrstuvwxyz"

# for ch in l:
#     if ch in n:
#         print("False")
#         break
# else:
#     print("True")




# PET Practice problems:

# Question 1: Remove Duplicates from a String
# Problem Statement
# You are given a string that may contain repeated characters.
#  Write a Python program to remove all duplicate characters from the string and return a new string that contains only the first occurrence of each character, while preserving the original order.

# Input
# A single string s containing letters, digits, or symbols.

# Output
# A string with duplicate characters removed.
# Sample Input

# programming
# Sample Output

# progamin  


# s = "programming"
# r = ""
# for i in s:
#     if i not in r:
#         r = r + i
# print(r)


# n = "AbdulKalam"
# r = ""
# for i in n:
#     if i not in r:
#         r = r + i
# print(r)

# n = "nagaarjun"
# r = ""
# for i in n:
#     if i not in r:
#         r = r + i
# print(r)

# Question 2: Find the Longest Word in a Sentence
# Problem Statement
# You are given a sentence consisting of multiple words separated by spaces.
#  Write a Python program to find and print the longest word in the sentence.
# If two or more words have the same maximum length, print the first occurring word.
# Input
# A single line string representing a sentence.
# Output
# The longest word in the sentence.
# Sample Input

# Python programming is very interesting
# Sample Output

# programming
# Explanation
# Word lengths:
# Python → 6
# programming → 11
# is → 2
# very → 4
# interesting → 11
# programming appears first among the longest words.


# n = "Python programming is very interesting"
# w = n.split()
# l = ""
# for i in w:
#     if len(i) > len(l):
#         l = i
# print(l)

# a = "my favourite player is cristiyano ronaldo"
# b = a.split()
# c = ""
# for i in b:
#     if len(i) > len(c):
#         c = i 
# print(c)


# n = input("Enter the sentences= ")
# b = n.split()
# c = ""
# for i in b:
#     if len(i) > len(c):
#         c = i
# print(c)

# Question - 1
# ------------

# PET Practice Problems:

# Question 1:
# Count the number of digits of a given number N.
# Size of the integer ranges from 1<N<100000.
# NO STRINGS CONVERSIONS ALLOWED.

# Sample Input:
# 548

# Sample Output:
# 3
# Explanation:  three digits allowed

# n = 460
# c = 0

# while n > 0:
#     n = n // 10
#     c = c + 1
# print(c)

# n = 4403
# c = 0

# while n > 0:
#     n = n // 10
#     c = c + 1
# print(c)



# n = "29403"
# c = 0
# for i in range(len(n)):
#     c = c + 1
# print(c)


# number = str(input("Enter n value= "))
# count = 0

# for i in str(number):
#     count = count + 1
# print(count)


# n = 2345
# c = 0

# for i in str(n):
#     c = c + 1
# print(c)



# Question 2:
# ------------

# Given 2 strings S,K.

# Print the string after deleting K.
# If K not found print the same string.
# Test Case 1:
    
# Sample Input:
# S = "programming"
# K = "gramm"
# Sample Output:
# "proing"

# Test Case 2:

# Sample Input:
# S = "testcase"
# K = "case"
# Sample Output:
# "test"


# nagaarjun
# gaa
# narjun



# n = "nagaarjun"
# k = "gaa"

# result = n.replace(k, "")
# print(result)

# n = "Kishore"
# m = "hore"

# r = n.replace(m, "")
# print(r)


# n = "programming"
# m = "gram"
# a = n.replace(m, "")
# print(a)



# students = ["Arun", "Bala", "rajan", "karthi", "Ragu"]
# maths = [80, 70, 50, 80, 75]
# physics = [90, 70, 80, 90, 80]
# chemistry = [80, 60, 90, 60, 90]

# subject = "physics"

# if subject == "maths":
#     marks = maths
# elif subject == "physics":
#     marks = physics
# elif subject == "chemistry":
#     marks = chemistry

# max_marks = marks[0]
# index = 0

# for i in range(1, len(marks)):
#     if marks[i] > max_marks:
#         max_marks = marks[i]
#         index = i

# print(students[index])
    


# n = [3,5,35,9,0,2]
# b = n[0]
# for i in n:
#     if i>b:
#         b=i
# c=[]
# for j in n:
#     if j!=b:
#         c.append(j)


# a=c[0]
# for k in c:
#     if k>a:
#         a=k
# print(a)





# m = max(n)
# print(m)

# n = [3,5,35,9,0,2]
# m = min(n)
# print(m)

# Armstrong Number


# j = int(input("Enter the number: "))
# s = 0
# n = j
# while j > 0:
#     r = j % 10
#     s = s + r*r*r
#     j = j // 10
# if n == s:
#     print("Armstrong number")
# else:
#     print("Not an Armstrong number")


# # Polindrome Number

# j = int(input("Enter the value= "))
# s = 0
# p = j 

# while j > 0:
#     r = j % 10
#     s = j * 10 + r
#     n = n // 10

# if p == s:
#     print("Polindrome Number")
# else:
#     print("Not Polindrome Number")



# j = int(input("Enter the value = "))
# s = 0
# p = j

# while j > 0:
#     r = j % 10
#     s = s * 10 + r
#     j = j // 10

# if p == s:
#     print("Palindrome Number")
# else:
#     print("Not Palindrome Number")



# first_list = [4, 1, 2, 3, 5]
# second_list = [1, 0, 0, 1, 2, 1, 0, 2]
# count_1=0
# count_2=0
# sum_1=0
# sum_2=0
# avg_1=0
# avg_2=0
# for i in first_list:
#     sum_1=sum_1+i
#     count_1=count_1+1
#     avg_1=sum_1/count_1
# for i in second_list:
#     sum_2=sum_2+i
#     count_2=count_2+1
#     avg_2=sum_2/count_2
# if avg_1 < avg_2:
#     print(second_list)
# elif avg_1 > avg_2:
#     print(first_list)
# elif avg_1 == avg_2:
#     print("Both are equal")

# f = [3, 0, 5, 2, 1]
# s = [9, 0, 2, 1, 0]

# c1 = 0
# c2 = 0

# s1 = 0
# s2 = 0

# a1 = 0
# a2 = 0

# for i in f:
#     s1 = s1 + i
#     c1 = c1 + 1
#     a1 = s1/c1
# if a1 < a2:
#     print(s)
# elif a1 > a2:
#     print(f)
# elif a1 == a2:
#     print("Both are equal")


# You are given the stock price for 3 consecutive days (P1, P2, P3)

# The Goal:

# If the price is strictly increasing, print "Strong Buy".

# If the price is strictly decreasing, print "Strong Sell".

# If the price went up then down, print "Hold - Peak reached".

# If the price went down then up, print "Hold - Bottom reached".

# Example

# If p1 = 10, p2 = 20, p3 = 30, Then Print "Strong Buy"
# If p1=10, p2 = 5, p3 = 3, Then Print "Strong Sell"
# If p1 = 10, p2 = 20, p3 = 5, Then Print "Hold - Peak Reached"
# If p1 = 20, p2 = 5, p3 = 15, Then Print "Hold - bottom reached”





# p1 = 10
# p2 = 20
# p3 = 30

# if (p1 < p2 and p2 < p3):
#     print("Strong Buy")
        
# elif (p1 > p2 and p2 > p3):
#     print("Strong Sell")
        
# elif (p1 < p2 and p2 > p3):
#     print("Hold - Peak reached")
        
# elif (p1 > p2 and p2 < p3):
#     print("Hold - Bottom reached")
    

# You are given a list of integers.
# Find and print an index i such that:

# num_list[i] == i

# Rules
# If multiple such indices exist, print the first one.

# If no such index exists, print -1.

# Input:

# num_list = [-3, 0, 2, 3, 10]

# output:

# 2

# Explanation:

# At index 2, value = 2 → matches index

# For example:

# Test	Result
# find_index([-10, -5, 0, 3, 7])
# 3
# find_index([-3, 0, 2, 3, 10])
# 2




# def find_index(num_list):
    
    

#     for i in range(len(num_list)):
#         if num_list[i] == i:
#             print(num_list[i])
#             break
#     else:
#             print("-1")




