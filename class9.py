# a= int(input("enter the year: "))
# b= int(input("enter the month: "))

# print(a+b)

# def Gree(): #define a function
#   print("hello greeting from sheriyansh")

# Gree() #function call
# Gree() 
# Gree() 
# Gree() 

# def Greet(): #define a function
#   return "hello greeting from sheriyansh"

 
# result=Greet()
# print(result )

# def add(a,b): #define a function
#   return a+b 
# print(add(5,5))

# def add(a,b): #define a function
#   print(a+b) 

# add(5,5)
# add(9,10)


#check number plindrome or not
# def palindrome(num):
#     tem = num
#     rev= 0
#     while(tem>0):
#         rev = rev*10 + tem%10
#         tem //=10
#     if rev == num:
#         print("Number is palindrome")
#     else:
#         print("Number is not palindrome")

# palindrome(121)


# def addition(a,b):
#   print(a+b)
# addition(b=5,a=10) #ager hamne keyword ek ko assign kiya to dusre ko bhi assign karna hoga



#default value set at last
def addition(a,b,c=15): #default argument - matlb ager koi c ki value koi assign nhi ker rah evo c ki value 15 hi rhegi
  print(a+b+c)
addition(12,10,30)  #c ki value 30 assign ho gyi kyunki hamne call me c ki value di h
addition(12,10)  #c ki value 15 hi rhegi kyunki hamne call me c ki value nhi di h
