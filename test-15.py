#a=10
#b=40
#print('values before swapping are :', a, b)
#temp=a
#a=b
#b=temp
#print("values after swapping are : ",a , b)
# This code swaps two numbers using different methods and prints a birthday message.
#a=30
#b=50
#print('values before swapping are :', a, b)
#a=a+b
#b=a-b
#a=a-b
#print("values after swapping are : ",a , b)

# This code defines a function to print a birthday message and calls it.

# def happy_birthday():
#     print("happy birthday to me")
#     print("i am 23 years old")
#     print("thank you for the wishes")
#     print()
# happy_birthday()

# def greet(name):
#     print("hello " +name+ " how are you")
#     print()
# greet("maryam hayat")
# greet("iqra hayat")

# This code defines a function to perform basic arithmetic operations and calls it with two numbers.

# def calculations():
#     num1=float(input("enter the first number : "))
#     num2=float(input("enter the second number : "))
#     addition=num1+num2
#     print("addition",addition)
#     subtraction=num1-num2
#     print("subtraction",subtraction)
#     product=num1*num2
#     print("product",product)
#     remainder=num1%num2
#     print("remainder",remainder)
#     quotient=num1/num2
#     print("quotient",quotient)
#     exponent=num1**num2
#     print("exponent",exponent)
# calculations()


# This code defines functions for basic arithmetic operations and calls them to demonstrate their functionality.

# def add(a, b):
#     return a + b
# result = add(5, 3)
# print(result)

# def sub(a, b):
#     return a - b
# result = sub(5, 3)
# print(result)

# def mul(a, b):
#     return a * b
# result = mul(5, 3)
# print(result)

# def div(a, b):
#     return a / b
# result = div(5, 3)
# print(result)

#this code defines a function that return the even number 
# def identify_even_number():
#     print("entering the number to check if it is even or odd")
#     number = int(input("Enter a number: "))
#     if number % 2 == 0:
#         print("The number is even.")
#         return True
#     else:
#         print("The number is odd.")
#         return False
# identify_even_number()


# #this code is to check the min amax number
# def finding_min_max():
#     num1 = int(input("Enter the first number: "))
#     num2 = int(input("Enter the second number: "))
#     if num1 > num2:
#         print(num1, "is greater than", num2)
#         print("The maximum number is:", num1)
#     else:
#         print(num2, "is greater than", num1)
#         print("The maximum number is:", num2)
# finding_min_max()

# #through parameters
# def find_min(a, b):
#     return a if a < b else b
# result = find_min(10, 20)
# print(result)

# #this code is to find the square of a number
# def finding_square(num):
#     return num ** 2
# result = finding_square(5)
# print(result)

# #through user input
# def find_square():
#     num = int(input("Enter a number to find its square: "))
#     square = num ** 2
#     print("The square of", num, "is", square)
# find_square()
# no_of_leaves=int(input("enter the number of leaves :: "))
# def absentees(no_of_leaves):
#     if no_of_leaves < 5:
#         print("the grades are 90% ")
#     elif no_of_leaves <= 10:
#         print("the grades are 80% ")
    
#     elif no_of_leaves <= 15:
#         print("the grades are 65% ; try to improve it ")
#     else:
#         print("you are dropped out")
# absentees(int(no_of_leaves))

# module1_score = int(input("Enter your Module 1 marks: "))
# def check_marks(module1_score):
#     if module1_score >= 80:
#         print(" You qualify for Module 2. Choose your specialization:")
#         module2_marks = int(input("Enter your Module 2 marks: "))
        
#         if module2_marks >= 90:
#             print(" You are selected for Cyber Security.")
#         elif module2_marks >= 85:
#             print(" You are selected for Gaming.")
#         elif module2_marks >= 80:
#             print(" You are selected for AI.")
#         elif module2_marks >= 75:
#             print(" You are selected for Web Development.")
#         elif module2_marks >= 70:
#             print(" You are selected for UI/Graphics.")
#         else:
#             print(" You need to improve your Module 2 marks to qualify for a specialization.")

#     elif module1_score >= 60:
#         print(" You did not qualify for Module 2.")
#         module1_low_score = int(input("Enter your general marks: "))

#         if module1_low_score >= 70:
#             print(" You can reappear in the test next week.")
#         else:
#             print(" You can reappear in 2 months.")

#     else:
#         print(" You will not be able to appear again for 6 months.")
#         print(" Please try to complete all basic courses then apply again.")

# check_marks(module1_score)





assumed_balance=5000
withdrawl_amount= int(input("enter the amount you want to withdraw in PKR: "))
if withdrawl_amount > assumed_balance:
    print("Insufficient Funds . ")
elif withdrawl_amount %500!=0:
    print("Please enter the amount in multiples of 500.")
else: 
    amount = assumed_balance - withdrawl_amount
    print("allow the withdrawl and print new balance : ", amount)


sum=0
for i in range(1,34):
    sum = sum + i
    print("the sum is equal to : ", sum)