#question 1
# a = int(input("Enter a number: "))
# b = int(input("Enter the b number: "))

# if a>b:
#   print(f"{a} is the greater then {b}")
# elif a<b:
#   print(f"{b} is the greater then {a}")
# else:
#   print("both are equal")

#Question 2

# gen = input("please tel your gender in character(m,f): ")

# if gen=='m' or gen=='M':
#   print("Hello Sir")
# elif gen=='f' or gen=='F':
#   print("Hello Ma'am")  
# else:
#   print("wrong input only provide m or f")

#question 3

# a = int(input("Enter the number: "))
# if a%2 ==0:
#   print(f"{a} is even number")
# else:
#   print(f"{a} is odd number")

#question4
# name = input("enter your name: ")
# age = int(input("Enter your age: "))

# if age>=18:
#   print(f"{name},you are eligiable to vote")
# else:
#   print(f"{name}, you are not eligible to vote , wait for {18-age} years")

#question 5
# a = int(input("Enter the day: "))

# if a==1:
#   print("Monday")
# elif a==2:
#   print("Tuesday")
# elif a==3:
#   print("Wednesday")
# elif a==4:
#   print("Thursday")
# elif a==5:
#   print("Friday")
# elif a==6:
#   print("Saturday")
# elif a==7:
#   print("Sunday")
# else:
#   print("Invalid input! Please enter a number between 1 and 7.")

#QUESTION 6

# a= int(input("Enter the number a: "))
# b= int(input("Enter the number b: "))
# c= int(input("Enter the number c: "))

# if(a>b and a>c):
#   print(f"a is the largest number:{a}"  )
# elif(b>c and b>a):
#   print(f"b is the largest number:{b}")
# elif(c>a and c>b):
#   print(f"c is the largest number:{c}")
# elif(a==b or b==c or c==a):
#   print("any two number are equal")
# else:
#   print("all are equal")

#question 7

# a = int(input("enter the year: "))

# if(a%4==0 and a%100!=0) or (a%400==0):
#   print(f"{a} is a leap year")
# else:
#   print(f"{a} is not a leap year") 

#question 8
# a = int(input("Enter the total  amount:"))

# if a>1000:
#   dis = (a/100)*10
#   print(f"you got 10% discount : {dis} \n your total amount is : {a-dis}")
# elif a>5000:
#    dis = (a/100)*20
#    print(f"you got 20% discount : {dis} \n your total amount is : {a-dis}")
# else:
#    print(f"you got no discount \n your total amount is : {a}")

# char = input("please enter a alphabet: ")
 
# if char in "aeiouAeIOU":
#   print(f"{char} is a vowel")
# else:
#   print(f"{char} is a consonant")