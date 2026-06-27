from array import *

def fib(n):
    print(0)
    print(1)
    count = 0
    arr = array('i',[])
    arr.append(0)
    arr.append(1)
    for i in range(n):
        arr.append(arr[len(arr) - 1] + arr[len(arr) - 2])
    print(arr[n-1])

fib(5)