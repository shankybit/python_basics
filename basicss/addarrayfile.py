from numpy import *

arr1 = array([6,21,43,8,54])
arr2 = array([7,22,56,77,99])

arr3 = arr1 + arr2

print(arr3)

print(concatenate([arr1,arr2]))

arr4 = array([
    [3,7,4],
    [66,9,12]
])

print(arr4.size)

arr5 = arr4.flatten()

print(arr5)

arr6 = array([
    [5,8,12,43,55,66],
    [56,87,21,11,19,77]
])

arr7 = arr6.reshape(2,2,3)

print(arr7)

m = matrix('1 2 7; 67 88 9; 72 11 33')

print(m)
