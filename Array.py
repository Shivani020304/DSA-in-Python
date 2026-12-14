# array by Array module


from array import *

# arr = array('i',[1,2,3,4,5,6,7,8,9,10])           #i is type code, int =1, u = char
# print(arr)

# for i in range(0,6):
#     print(arr[i])
    
# for i in range(0,len(arr)):
#     print(arr[i])   
    
# for x in arr:
#     print(x, end=" ")
    
# print()
# arr.reverse()                      #reverse()
# for x in arr:
#     print(x, end=" ")

# print()
# arr.insert(2,22)                      #insert(index,value)
# for x in arr:
#     print(x, end=" ")
    
# print()
# arr.append(100)                      #append(value) last me hi add krta h 
# for x in arr:
#     print(x, end=" ")
    
# print()
# arr[5] = 76            # value override
# for x in arr:
#     print(x, end=" ")
  
# print()  
# copyarr = array(arr.typecode,(a for a in arr))           #a is list jisme sab store ho rhe h 
# for x in copyarr:
#      print(x, end=" ")
     
# print()
# copyarr.pop(3)       #delete krne wale ka index dete h 
# for x in copyarr:
#      print(x, end=" ")
     
# print()
# copyarr.remove(7)       #delete krne wale ka value dete h 
# for x in copyarr:
#      print(x, end=" ")
     
# print()
# #sliceing
# slice = arr[2:6]          
# for x in slice:
#      print(x, end=" ")

# print()
# r = arr[::-1]                   #reverse by sliceing
# for x in r:
#      print(x, end=" ")
     
# print()
# arr = array('i',[])           #taking array as input from user
# n = int(input("Enter a number: "))
# for i in range(0,n) :
#     arr.append(int(input("Enter next number: ")))
# for x in arr:
#      print(x, end=" ")

arr = array('i',[1,2,3,4,5,6,7,8,9,10])  #index find
i = arr.index(8)
print(i)                   