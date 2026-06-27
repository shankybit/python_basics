from array import *


def count(lst):
    arr = array('i',[])
    cou = 0
    for i in lst:
        if i % 2 == 0:
            i = i + 2
            arr.append(i)
        else:
            i = i + 1
            arr.append(i)
    print(arr)

listslst = [45,8,21,2,98,12,33,17]

count(listslst)
