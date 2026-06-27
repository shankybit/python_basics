class Student:

    school = 'Teacher'

    def __init__(self,m1,m2,m3):
        self.m1 = m1
        self.m2 = m2
        self.m3 = m3
        self.lap = self.Laptop()

    def avg(self):
        return (self.m1+self.m2+self.m3)/3

    @classmethod
    def info(cls):
        return (cls.school)

    @staticmethod
    def info():
        print("This is a static method")


    class Laptop:
        def __init__(self):
            self.brand = "HP"
            self.cpu = "i7"
            self.ram = "16gb"




s1 = Student(66,87,45)
s2 = Student(55,88,43)

print(s2.avg())
print(s1.avg())