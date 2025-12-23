#  question 1

# for i in range(11):
#   print(f"{i} :hello world")

# question 2
# n = int(input("Enter a number: "))
# for i in range(1,n+1):
#   print(i)

# question 3
# n = int(input("Enter a number: "))
# for i in range(n,0,-1):
#   print(i)

# question 4 sum of natural numbers
# n = int(input("Enter a number: "))
# sum = 0
# for i in range(1,n+1):
#   sum = sum + i
# print(int(sum))

#question 6 factorial of a number
# n = int(input("Enter a number: "))
# fact = 1
# for i in range(1,n+1):
#   fact *= i
# print(fact)

# question 7 yaha hamko 1 to n tak ke odd number ka sum or even number ka sum alag alag karna hai
# n = int(input("Enter a number: "))
# sum_even = 0
# sum_odd = 0
# for i in range(1,n+1):
#   if i%2 == 0:
#    sum_even += i
#   else:
#     sum_odd += i
# print(f"sum of even numbers is: {int(sum_even)}")
# print(f"sum of odd numbers is: {int(sum_odd)}")


  #question 8 print all the factor of number
# n = int(input("Enter a number: "))
# factors_sum = 0
# for i in range(1,n+1):
#   if n % i == 0:
#     factors_sum += i
# print(int(factors_sum))

 

# question 10

# a= int(input("tell your value: "))
# b= int(input("tell your exponent: "))
# power = 1

# for i in range(b):
#   power*= a
# print(power)

# question 11 checkimg prime number method 1
# n = int(input("Enter a number (prime check):  "))
# count = 0
# for i in range(1,n+1):
#   if n%i==0:
#     count= count + 1

# if count == 1:
#   print(f"{n} is not a prime number")
# elif count == 2:
#   print(f"{n} is a prime number")
# else:
#   print(f"{n} is not a prime number")


#method 2
n = int(input("Enter a number (prime check):  ")) 

for i in range(2,n):
  if n%i==0:
    print(f"{n} is not a prime number")
    break
else:
  print(f"{n} is a prime number")

