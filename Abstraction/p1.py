from abc import ABC,abstractmethod

class calculator(ABC):

    @abstractmethod
    def add(self):
        pass

    @abstractmethod
    def multiply(self):
        pass

    @abstractmethod
    def subtraction(self):
        pass

    @abstractmethod
    def division(self):
        pass

