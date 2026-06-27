from array import *


arr = array('i', [])

n = int(input("Enter the size of the array"))

for i in range(n):
    x = int(input("Enter the value of the array"))
    arr.append(x)

newArr = array(arr.typecode, (a*a for a in arr))
for i in range(len(newArr)):
    print(newArr[i])


for i in range(len(arr)):
    print(arr[i])
