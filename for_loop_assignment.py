# for loop assignments:-
#   Example 1: Print the first 10 natural numbers using for loop.
# n=int(input("Enter any no : "))
# for i in range(1,n+1) :
#     print(i,end=" ")

# Example 2: Python program to print all the even numbers within the given range.
# n=int(input("Enter any no : "))
# for i in range(2,n+1,2) :
#     print(i,end=" ")

# Example 3: Python program to calculate the sum of all numbers from 1 to a given number.
# n=int(input("Enter any no : "))
# sum=0
# for i in range(1,n+1) :
#     sum+=i
# print(sum)

# Example 4: Python program to calculate the sum of all the odd numbers within the given range.
# n=int(input("Enter any no : "))
# sum=0
# for i in range(1,n+1,2) :
#     sum=sum+i
# print(sum)

# Example 5: Python program to print a multiplication table of a given number
# n=int(input("Enter any no : "))
# for i in range(1,11) :
#     print(f'Table of {n} * {i} =',n*i)

# Example 6: Python program to display numbers from a list using a for loop.
# n=eval(input("Enter any list : "))
# for i in n : 
#     print(i,end=" ")

# Example 7: Python program to count the total number of digits in a number.
# n=input("Enter any no : ")
# count=0
# for i in n :
#     count+=1
# print(count)

# Example 8: WAP to check given string is palindrome or not. (madam=madam)
# s=input("Enter a word : ")
# if s==s[::-1] :
#     print(f'Given word {s} is palindrome')
# else :
#     print(f'Given word {s} is not a palindrome')

# Example 9: Python program that accepts a word from the user and reverses it.
# word=input("Enter a word : ")
# reverse=word[::-1]
# print("Reversed word :",reverse)

# Example 10: Python program to check if a given number is an Armstrong number.
# (153=1**3+5**3+3**3)
# n=int(input("Enter any no : "))
# x,y,sum,td=n,n,0,0
# while n>0 :
#     td=td+1
#     n=n//10
# while x>0 :
#     ld=x%10
#     sum=sum+ld**td
#     x=x//10
# if y==sum :
#     print("Armstrong no")
# else :
#     print("Not a armstrong no")

# Example 11: Python program to count the number of even and odd numbers from a series of numbers.
# n=int(input("Enter any no : "))
# even,odd=0,0
# for i in range(1,n+1) :
#     if i%2==0 :
#         even+=1
#     else :
#         odd+=1
# print("Even no :",even)
# print("Odd no :",odd)

# Example 12: Python program to display all numbers within a range except the prime numbers.
# start=int(input("Enter a starting no : "))
# end=int(input("Enter a ending no : "))
# for num in range(start,end+1) :
#     if num>1 :
#         for i in range(2,num) :
#             if num%i==0 :
#                 print(num,end=" ")
#                 break

# Example 13: Python program to get the Fibonacci series.
# (0,1,1,2,3,5,8,13,21.................)
# n = int(input("Enter number of terms: "))
# a = 0
# b = 1
# print(a)
# print(b)
# for i in range(2, n):
#     c = a + b
#     print(c)
#     a = b
#     b = c

# Example 14: Python program to find the factorial of a given number.
# n = int(input("Enter a number: "))
# fact = 1
# for i in range(1, n + 1):
#     fact *= i
# print("Factorial =", fact)

# Example 15: Python program that accepts a string and calculates the number of digits and letters.
# s = input("Enter a string: ")
# letters = 0
# digits = 0
# for i in s:
#     if i.isalpha():
#         letters += 1
#     elif i.isdigit():
#         digits += 1
# print("Letters =", letters)
# print("Digits =", digits)

# Example 16: Write a Python program that iterates the integers from 1 to 25.
# for i in range(1, 26):
#     print(i)

# Example 17: Python program to check the validity of password input by users.
# password = input("Enter password: ")
# if len(password) >= 8:
#     print("Valid Password")
# else:
#     print("Invalid Password")

# Example 18: Python program to convert the month name to a number of days.
# month = input("Enter month name: ").lower()
# if month in ["january", "march", "may", "july", "august", "october", "december"]:
#     print("31 days")
# elif month in ["april", "june", "september", "november"]:
#     print("30 days")
# elif month == "february":
#     print("28 or 29 days")
# else:
#     print("Invalid month")