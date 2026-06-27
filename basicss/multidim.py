from numpy import *

arr1 = array([
    [1,2,3],
    [3,5,8],
    [4,8,9],
    [5,4,3]
])

arr2 = arr1.flatten()
print(arr1.size)
print(arr2)

arr3 = arr2.reshape(2,6)
print(arr3)

m = matrix('1,2,3;5,7,9;4,11,8')
mm = matrix('2,6,9;5,1,3;8,7,6')
print(m)

mmm = m*mm
print(mmm)

print(diagonal(m))
print(m.max())