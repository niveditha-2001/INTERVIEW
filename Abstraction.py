# Abstraction: It is a phenomenon of hiding the implementation
# from the user by making them to work on its functionalities.
# 1.Abstract method
# 2.Abstract class
# 3.Concrete class/normal class
from abc import ABC, abstractmethod
class Animal(ABC):
    @abstractmethod
    def sound(self):
        pass
class Dog(Animal):
    def sound(self):
        return "Bark"

class Cat(Animal):
    def sound(self):
        return "Meow"

# Using abstraction
animals=[Dog(),Cat()]
for i in animals:
    print(i.sound())

