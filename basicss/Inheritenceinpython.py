class A:
    def feature1(self):
        print("Feature 1 is working")

    def feature2(self):
        print("Feature 2 is working")

class B(A):
    def feature3(self):
        print("Feature 3 is working")

    def feature4(self):
        print("Feature 4 is working")

class C(B):
    def feature5(self):
        print("Feature 5 is working")

a1 = A()

a1.feature1()
a1.feature2()

b1 = B()
b1.feature1()

class AA():
    def featutr(self):
        print("Multiple")

class AB():
    def featrin(self):
        print("Multiple inh")

class D(AA,AB):
    def feature6(self):
        print("Feture6 is working")

d1 = D()
c1 = C()

d1.featrin()

c1.feature2()
