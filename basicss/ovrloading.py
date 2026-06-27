class Student:

    def __init__(self,m1,m2):
        self.m1 = m1
        self.m2 = m2

    def sum(self,a=None,b=None,c=None):
        if(a != None and b != None and c != None):
            s = a + b + c
            return s
        elif(a != None and b!= None):
            s = a + b
            return s
        else:
            s = a
            return s


s1 = Student(44,76)

print(s1.sum(4,9))


class A:
    def show(self):
        print("In A show")


class B(A):
    # pass
    def show(self):
        print("In B show")

a1 = A()

b1 = B()

a1.show()
b1.show()

