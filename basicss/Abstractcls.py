from abc import ABC,abstractmethod

class Computer(ABC):

    @abstractmethod
    def process(self):
        pass


class Laptop(Computer):

    def process(self):
        print("Its running")


class Programmer:
    def work(self):
        print("Solving Bugs")

class Whiteboard:
    def write(self,com):
        print("Writing")
        com.process()

prog1 = Programmer()

prog1.work()

lap1 = Laptop()
# lap1.process()

w1 = Whiteboard()
w1.write(lap1)