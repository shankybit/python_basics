class A:
    def __init__(self):
        print("In A Init")

    def feature1(self):
        print("Feature 1_A working")

    def feature2(self):
        print("Feature 2 working")

class B():
    def __init__(self):
        # super().__init__()
        print("In B Init")

    def feature1(self):
        print("Feature 1_B working")

    def feature4(self):
        print("Feature 4 working")


class C(B,A):
    def __init__(self):
        super().__init__()
        print("In C Init")


c1 = C()
c1.feature1()
