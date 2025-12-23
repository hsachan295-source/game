# a = 0
# while a<=10:
#   print(a)
#   a+=1

# question 2 print table of a number
# a = 10
# while a>=0:
#   print(a)
#   a-=1  

# for i in range(1,11):
#   print(i,end=' ')
#   if i == 6:
#     break

# print()
# a = 1
# while a <= 10:
#   print(a,end=' ')
#   a = a+1
#   if a ==8:
#    break

# a = 1
# while a <= 10:
#   a = a+1
#   if a ==5: #ager 6 skip ho jae 
#    continue
#   print(a,end=' ')

# for i in range(1,11):
#   if i == 6:
#     continue
#   print(i,end=' ')

# for i in range(1,11):
#   print(i,end=' ')
#   if i == 6:
#     break

# for i in range(1,6):
#   if i == 8:
#     break #break statement execute ho jata hai else statement nhi hota
#   print(i)
# else:
#   print("no break executed")

#REVERSE NUMBER

# n = input("enter a number: ")

# leng = len(n)

# while int(leng)>=1:
#   print(n[int(leng)-1],end='')
#   leng -=1


#reversenumber
 
# n = int(input("enter a number: "))
# while n>0:
#   ans = n%10
#   print(ans,end='')
#   n = n//10

#question3.


# n = int(input("enter a number: "))
# sum = 0
# while n>0:
#   sum += n%10
  
#   n = n//10

# print(sum)


#question4 rversed

# n = int(input("enter a number: "))

# rev=0

# while n>0:
#   rev = rev*10 + n%10
#   n //=10

# print(rev)

# n = int(input("enter a number: "))
# copy = n
# rev = 0
# while n>0:
#   rev = rev*10 + n%10
#   n //=10
   
# if rev == copy:
#   print("palindrome")
# else:
#   print("not palindrome")

#question
# a =25
# dup = a

# square = a**2 # 625

# leng = len(str(a)) #2

# extract = square%(10**leng) # 25
# if extract == dup:
#   print("your number is automorphic")
# else:
#   print("not automorphic")


#question another method aotomorphic
a =25
dup = a

square = a**2 # 625
count =0
while a>0:
  count = count +1
  a//=10

extract = square%(10**count) # 25
if extract == dup:
  print("your number is automorphic")
else:
  print("not automorphic")




   

