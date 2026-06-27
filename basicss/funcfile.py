
def greet():
    print("Hello")
    print("World")

greet()

def addtwoNumb(a,b):
    return(a+b)

print(addtwoNumb(45,89))

a = 10
def update(x):
    print(id(x))
    x = 8
    print(x)
    print(id(x))

print(id(a))
update(a)


def person(name, age):
    print("Hello "+name+" of "+age+" years old")

name = input("Enter your name: ")
age = input("Enter your age: ")

person(name, age)

