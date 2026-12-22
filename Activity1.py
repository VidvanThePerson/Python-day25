from abc import ABC,abstractmethod
class Absclass(ABC):
    def print(self,x):
        print("Passed value",x)
    @abstractmethod
    def task(self):
        print("We are inside the Absclass task")
        #Abstracting this 👆
class test_class(Absclass):
    #defining and printing in lines 13-15
    def task(self):
        print("We are inside test_class task")
test_obj = test_class()
test_obj.task()
test_obj.print(100)