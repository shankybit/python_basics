
a = 5
b = 7

print(a+b)

print(int.__add__(a,b))

c = '5'
d = '6'

print(str.__add__(c,d))

class Student:

    def __init__(self,m1,m2):
        self.m1 = m1
        self.m2 = m2

    def __add__(self,other):
        m1 = self.m1 + other.m1
        m2 = self.m2 + other.m2
        s3 = Student(m1,m2)

        return s3

    def __gt__(self, other):
        r1 = self.m1 + self.m2
        r2 = other.m1 + other.m2
        if(r1 > r2):
            return True
        else:
            return False





s1 = Student(58,69)
s2 = Student(60,65)

print((s1.__add__(s2)).m1)

print(s2.__gt__(s1))
