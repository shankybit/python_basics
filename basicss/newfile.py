
def sum(a,*rest):

    c = a
    for i in rest:
        c = c + i
    print(c)

sum(5,7,23,89,45)


z = 11

def somefu():
    global z
    z = z+3
    print(z)
print(z)
somefu()
print(z)

