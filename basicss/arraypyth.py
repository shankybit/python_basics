from array import *

vals = array('i',[5,3,9,7,1])

newArr = array(vals.typecode,(a for a in vals))
vals.reverse()
print(vals[2])
for i in range(len(vals)):
    print(vals[i])

for i in range(len(newArr)):
    print(newArr[i])

j = 0
while j < len(newArr):
    print(newArr[j])
    j+=1