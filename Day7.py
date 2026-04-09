#Sort dictionary by key or value:
#Q:WA dunction to sort a dictionary by key or values in ascending or descending order
#logic:use the sorted()function with a custom key or use list comprehension:
# data = {"C":3, "B":2, "A":1}
# # Ascending by key
# asc_key = dict(sorted(data.items()))
# print("Ascending by key:", asc_key)
# # Descending by value
# desc_value = dict(sorted(data.items(), key=lambda x: x[1], reverse=True))
# print("Descending by value:", desc_value)


#Remove all elements from a dictionary
#Q:WA function to remove all elements from a dictionary
#logic:use the clear()method or assign an empty dictionary
# Remove all element from a dictionary
# data={"A":1,"B":2,"C":3}
# data.clear()
# print(data)


#count the number of non-empty values in a dictionary
#Q:WA function to count the number of non-empty values in a dictionary
#logic:iterate through the dictionary and count values that are not empty
# d = {"A": 1, "B": "", "c": 3, "D": None,"E":"Five"}

# count = 0
# for i in d.values():
#     if i:
#         count += 1

# print(count)


#============================================================================
 
#find the bioggest no
# def findtheBiggestNumber(array):
#     firstValue =array[0]-------------------------------------->O(1)
#     for i in range(1,len(array)):-------------------->o(n)
#         if array[i]>firstValue:---------------------->O(1)---
#             firstValue =array[i]---------------->O(1)-------->O(n)
#     return firstValue--------------------------->O(1)-------

# array=[2,4,5,6,7,1,9,3,4,5,6]
# print(findtheBiggestNumber(array))----------------------------->O(1)

#==========================================================================

# #Q:
# var = 'gasgs54@vscsdls'
# count = 0

# for i in var:
#     z = ord(i)   # typecast in  # print(z)
#     if z >= 97 and z <= 122:
#         continue
#     elif z >= 48 and z <= 57:
#         continue
#     else:
#         count += 1

# print(count)

#===========================================================================

# import math

# n = int(input())
# arr = list(map(int, input().split()))

# count = 0

# for num in arr:
#     root = int(math.sqrt(num))
#     if root * root == num:
#         count += 1

# print(count)
#==============================================================================

# def linearSearch(array,target):
#     for i in range(len(array)):
#         if array[i]==target:
#             return i
#     return -1
    
# array=[1,2,3,4,5,6,7,8,9]
# target =5
# result =linearSearch(array,target)
# if result ==-1:
#     print("Not found")
# else:
#     print("Element found at index no =",result)   
# ==============================================================================

# def binarySearch(array, target):
#     start = 0
#     end = len(array)-1
#     while start <=end:
#         mid = start+end
#         if array[mid] == target:
#             return mid
#         elif array[mid] < target:
#             start = mid+1
#         else:
#             end = mid-1
#     return -1

# sortedArray = [1,2,3,4,5,6,7,8,9]
# target = 55
# result = binarySearch(sortedArray, target)
# if result == -1:
#     print("Not found")
# else:
#     print("Element found at index no ")
#==============================================================================

