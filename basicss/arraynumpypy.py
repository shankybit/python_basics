from array import *

arr = array('i',[])

n = int(input("Enter the array size: "))

for i in range(n):
    x = int(input("Enter the value: "))
    arr.append(x)

print(arr)

z = int(input("Enter the value to be searched: "))

for h in range(n):
    if z == arr[h]:
        print(h)
        break