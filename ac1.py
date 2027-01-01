from abc import ABC, abstractmethod

class ABSClass(ABC):
    def print(self, x):
        print(f"Passed Value: {x}")

    @abstractmethod

    def task(self):
        print("We are inside Abstract Class.")

class test_class(ABSClass):
    def task(self):
        print("We are inside test_class task.")

testobj = test_class()
testobj.task()
testobj.print(100)