# from numpy import *
# from array import *


#Find maximum and minimum element.

# arr = [23,78,56,45,89,44]
# great = 0
# small = arr[0]
# for i in range(0,len(arr)-1) :
#     if(great<arr[i+1]):
#         great = arr[i+1]
#     if(small>arr[i]):
#         small = arr[i]
# print(f"Greater number is:{great}")
# print(f"smaller number is:{small}")


#Find second largest element.

# arr = [54,98,76,22,14,90,5,45]
# greater = 0
# sec_greater = 0
# for i in arr:
#     if(i>greater):
#         sec_greater = greater
#         greater=i
        
#     elif(i>sec_greater and i!=greater):
#         sec_greater=i
# print(f"Greater number is:{greater}")
# print(f"second Greatest number is:{sec_greater}")


#Reverse an array.
arr = [1,2,3,4,5,6,7,8]

a = arr[::-1]

print(a)
    
#Check if array is sorted.

# arr = [1,2,3,4,5,6,7,8]
# is_sorted = True
# for i in range(0,len(arr)-1):
#     if(arr[i]>arr[i+1]):
#         is_sorted = False
#         break

# if is_sorted ==True:
#     print("Sorted")
# else:
#     print("Not Sorted")
        
        
# Rotate array by one position.

# arr = [1,2,3,4,5,6,7,8]
# a = arr[0]
# arr.pop(0)
# arr.append(a)
# print(arr)

# a=[]
# size = int(input("enter input size:"))
# for i in range(size):
#     arr = int(input("Enter value"))
#     a.append(arr)
# print(a)    
# first = a[0]
# for i in range(len(a)-1):
#     a[i] = a[i+1]
    
# a[-1] = first
# print(a)





#Count frequency of elements.

# arr = [1,2,3,4,5,6,5,8]

# for i in range(0,len(arr)):
#     count = 0
#     for j in range(0,len(arr)):
#         if arr[i]==arr[j] :
#             count = count+1  
            
#     print(f"{arr[i]} == {count}")      



#Find common elements between two arrays.

# arr1 = [6,2,8,4,5]
# arr2 = [5,6,7,4,8]
# common = []
# for i in range(0,len(arr1)):
#     for j in range(0,len(arr2)):
#         if arr1[i]==arr2[j] :
#             common.append(arr1[i])      
            
# print(common)      


#Find pairs whose sum equals K.
# arr = [5,6,2,1,7,4,8,3]
# n = 8
# li=[]
# for i in range(0,len(arr)):
#     for j in range(i+1,len(arr)):
#         if arr[i]+arr[j]==n:
#             li.append([arr[i],arr[j]])
# print(li)

# Move all zeros to the end.
# arr = [3,7,0,6,4,0,9,0,2]
# num=[]
# zero=[]
# for i in arr:
#     if i==0:
#         zero.append(i)
#     else:
#         num.append(i)
    
# arr1 = num + zero       
# print(arr1)
        


#Find difference between largest and smallest element.

# arr = [5,6,2,1,7,4,8,3]
# l = arr[0]
# s = arr[0]
# for i in arr:
#     if i>l:
#         l = i
#     elif i<s:
#         s = i
# print(l)
# print(s)
# print(l-s)
    
        
        
# Merge two arrays.

# arr1 = [5,6,7,8]
# arr2 = [1,2,3,4]
# arr = arr1 + arr2 
# print(arr)

# Count number of even and odd elements.

# arr = [5,6,2,1,7,4,3]
# even = 0
# odd = 0
# for i in arr:
#     if i%2==0:
#         even+=1
#     else:
#         odd+=1
# print(f"Even:{even} and Odd:{odd}")


# Find element greater than average.

# sum = 0
# size = int(input("Enter size: "))
# arr = []
# for i in range(size):
#     arr.append(int(input("Enter value")))
# print(arr)
# for i in range(len(arr)):
#     sum = sum + arr[i]
# print(sum)
# avg = sum /size
# print(avg)
# great =[]
# for i in arr:
#     if i>avg:
#         great.append(i)
# print(great)

    
# Check if all elements are unique.
# arr = [2, 7, 5, 8, 2, 4]
# for i in range(len(arr)):
#     for j in range(i+1,len(arr)):
#         if arr[i] == arr[j]:
#             print("Not unique !")
#             break

    
    
    
    
   
    
    











