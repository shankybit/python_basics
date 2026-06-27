from array import *

arr = array('i', [])

n = int(input("Enter the length of the array"))

for i in range(n):
    x = int(input("Enter a value in the array"))
    arr.append(x)

print(arr)

z = int(input("Enter the value to be searched"))
for i in range(len(arr)):
    if z == arr[i]:
        print(i)
else:
    arr.insert(1,z)

print(arr.index(z))
print(arr)
