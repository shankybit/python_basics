class Laptop:
    def config(self):
        print("Config is: ",self.cpu,self.ram)

    def __init__(self,cpu,ram):
        self.cpu = cpu
        self.ram = ram


class Computer:
    def conf(self):
        print("Config is: ",self.cpu,self.ram)

    def __init__(self,cpu,ram):
        self.cpu = cpu
        self.ram = ram

comp1 = Laptop("i5",8)
comp2 = Computer("i7",16)

comp1.config()
comp2.conf()

print(id(comp1))
#
# a=5
# a.bit_length()

class Student:
    def __init__(self):
        self.name = "Wiz"
        self.age = 22

    def compare(self,other):
        if self.age == other:
            print("Same age")
        else:
            print("Different age")

s1 = Student()
s2 = Student()
s2.age = 31

s1.compare(s2.age)

# print(s1.name, s1.age)

class Car:
    wheels = 8

    def __init__(self):
        self.mil = 10
        self.com = "BMW"

c1 = Car()
c1.wheels = 7
c2 = Car()

print(c2.wheels)




