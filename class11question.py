# a = [ 10, 20, 30, 40, 50 ]
# sum = 0

# for i in  a:
#     sum += i

# print(f"Sum of all elements in the list is: {sum}")
# print(f"Average of all elements in the list is: {sum / len(a)}")

# find largest element and its index in the list

# a= [1,45,23,89,45,90,12,36,82]
# max = a[0]
# index = 0

# for i  in range(len(a)):
#   if a[i]> max:
#     max = a[i]
#     index = i
# print(f"Maximum value is {max} at index {index}")

#find first and second largest element in the list
# a= [1,45,23,89,45,93,91,12,36,82]
# max = 0
# max2 = 0
# index = 0
# index2 = 0

# for i in range(len(a)):
#   if a[i]>max:
#     max2 = max
#     index2 = index
#     max = a[i]
#     index = i 
#   elif a[i] > max2: #max2 update kere ge 
#     max2 = a[i]
#     index2 = i
# print(f"First Maximum value is {max} at index {index}\nSecond Maximum value is {max2} at index {index2}")

#check the give element sorted or not
# a= [26,32,45,67,89,709]
# for i in range(len(a)-1):
#   if a[i]<a[i+1]:
#     continue
#   else:
#     print("list not sorted")
#     break
# else:
#   print("list is sorted")

# left rotation of list by one position
# a = [10,20,30,40,50]
# for i in range(len(a)-1):
#   a[i],a[i+1] = a[i+1],a[i] #use the swaping method here

# print(a)

# right rotation of list by one position
# a = [10,20,30,40,50]
# for i in range(len(a)-1,0,-1):
#   a[i],a[i-1] = a[i-1],a[i] #use the swaping method here
   
# print(a)
 
# left rotation of list by one position k time rotation

# k = int(input("Enter the number of rotations: "))
# a = [10,20,30,40,50]

# for i in range(k):
#   for i in range(len(a)-1):
#     a[i],a[i+1] = a[i+1],a[i] #use the swaping method here

# print(a)

#reverse the string without using extra space
# a = [10,20,30,40,50,60]
# b = len(a)-1
# for i in range(len(a)//2):
#   a[i],a[b]= a[b],a[i]
#   b -= 1
# print(a)


#linear search in the list
# a = [23,54,21,37,89,4,6221,83]
# target = int(input("Enter the element to be searched: "))
# for i  in range(len(a)):
#   if a[i] == target:
#     print(f"element found at index  {i}")
#     break
# else:
#   print("element not found")


# #binary search in the list apply only sorted array
# a = [12,16,34,45,67,89,90,123,145]
 
# target = int(input("Enter the element to be searched: "))

# start = 0
# end = len(a)-1
# mid = (start + end)//2

# while start <= end:
#   if a[mid] == target:
#     print(f"element found at index {mid}")
#     break
#   elif a[mid] <target:
#     start  = mid +1
#     mid = (start + end)//2
#   elif a[mid] > target:
#     end = mid -1
#     mid = (start + end)//2
# else:
#   print("element not found")

#Bubble sort algorithm
# a = [64, 34, 25, 90,12, 22, 11, 21]
# for j in range(len(a)-1):
#   for i in range(len(a)-1-j):
#     if a[i]>a[i+1]:
#       a[i],a[i+1] = a[i+1],a[i]
      
# print(a)     


# Selection sort algorithm

# a = [64, 34, 25, 90,12, 22, 11, 21]
# for i in range(len(a)-1):
#   min_index = i
#   for j in range(i+1,len(a)):
#     if a[j]<a[min_index]:
#       min_index = j
#       a[i],a[min_index] = a[min_index],a[i]
# print(a)