from numpy import *

arr1 = array([2,7,54,7])

arr2 = arr1.view()

arr1[1] = 44

print(id(arr2))
print(id(arr1))

arr3 = array([22,65,88,11])
arr4 = arr3.copy()

arr3[1] = 55

print(arr3)
print(arr4)
print(id(arr3))
print(id(arr4))