from abc import ABC, abstractmethod

class Animal(ABC):
    @abstractmethod
    def move(self):
        pass

class Dog(Animal):
    def move(self):
        print("i can bark")

class human(Animal):
    def move(self):
        print("i can walk and run")

p1=Dog()
p2=human()

p1.move()
p2.move()