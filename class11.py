# a = []
# print(type(a))

# list is  hetrogeneous nature = [12, "hello", 45.67, True] sabko kuchh store ker sakte int string float boolean complex number

# a=[1,1.4,12j,"hello",True,print(),str()]
# print(a)

# # lis  can store dubplicate values
# b =[1,1,2,2,2,2,4,4,4]

# #list is mutable that means you can chnage anythings
# c = [1,2,3,4,5]
#you can chnage 4.5 to 4 cause it is mutable


# s = "nature"
# print(s[0])  #n

# l = [10,20,30,40,50]
# print(l)
# print(l[0],l[-5])  #10,10
# print(l[:3])  #[10,20,30] list slicing and indexing method contain

# a = [12,67,78,34,38,298]
# a[3]=45
# print(a)  #[12, 67, 78, 45, 38, 298] This behave as mutable nature


#Refrence cpoy
# a= [12,67,78,34,38,298]
# b = a
# b[0]=100
# print(a)  #[100, 67, 78, 34, 38, 298] both a and b point to same memory location

# #Shallow copy
# a = [12,67,78,34,38,298]
# b = a.copy()
# b[0]=100  
# print(a)  #[12, 67, 78, 34, 38, 298] only b is changed a remain same
# print(b) # [100, 67, 78, 34, 38, 298]


# # #Deep copy
# import copy
# a = [12,67,78,34,38,298]
# b = copy.deepcopy(a)
# b[3]=100 
# print(a)  #[12, 67, 78, 34, 38, 298] only b is changed a remain same
# print(b) # [12, 67, 78, 100, 298]


# import copy
# a = [12,[67,78],[34,38],298]
# b = a.copy()  #shallow copy

# b[1][0]=100
# print(a)  #[12, [100, 78], [34, 38], 298] both a and b changed because of nested list
# print(b)  #[12, [100, 78], [34, 38], 298] yaha pe index a ko bhi change ker diya


#deep copy
# a = [12,[67,78],[34,38],298]
# b = copy.deepcopy(a)  #deep copy

# b[1][0]=100
# print(a)  #[12, [67, 78], [34, 38],
# print(b)  #[12, [100, 78], [34, 38], 298] only b is changed a remain same MATL YAHA Pe a ko change nahi kera hai

# #matlb shalow copy me nested list ke andar ki value change kerne pe dono change ho jate hai
# #deep copy me nested list ke andar ki value change kerne pe sirf copy wali change hoti hai original nahi hota

# a= [12,67,78,34,38,298]

# # for i in a:
# #     print(i)  #12 67 78 34 38 298

# for i in range(len(a)):
#     print(a[i],end=' ')  #12 67 78 34 38 298


# help(list)

# a=[10,20,30,40,50]
# a.append(60)
# print(a)  #[10, 20, 30, 40, 50, 60]

# a=[10,20,30,40,50]
# a.clear()
# print(a)    #[]

#ager muje koi element ko count kerna ho list kiti bar aya hai to count use karunga
# a = [10,20,30,40,50,10,10,10]
# c = a.count(10)
# print(c)  #4

# a = [10,20,30,40,50,10,10,10]
# print(a.index(30))  #2


# a= [12,67,78,34,38,298]
# a.insert(3,400)
# print(a) #[12, 67, 78, 400, 34, 38, 298]


# a= [12,67,78,34,38,298]
# b = a.pop() # pop ko specific index ke liye bhi use ker sakta hu
# print(b)  #298 last element ko remove kerta hai or value return kerta hai tabhi value print ho rahi hai
# print(a)  #[12, 67, 78, 34, 38]


#sort function
a= [12,67,78,34,38,298]
a.sort()
print(a)  #[12, 34, 38, 67, 78, 298]