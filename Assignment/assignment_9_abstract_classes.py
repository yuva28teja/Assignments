# Assignment-9: Abstract Classes in Python

from abc import ABC, abstractmethod
import math

# 1 & 6. Abstract Class with Abstract and Non-Abstract Methods
class Animal(ABC):

    @abstractmethod
    def sound(self):
        pass

    @abstractmethod
    def movement(self):
        pass

    def display(self):
        print("This is a non-abstract method in Animal class.")


# 2. Child Class implementing all abstract methods
class Dog(Animal):

    def sound(self):
        print("Dog barks")

    def movement(self):
        print("Dog runs")


# 3 & 4. Access Non-Abstract Method and Call Implemented Abstract Methods
print("3 & 4. Child Class Object")
dog = Dog()

# Calling inherited non-abstract method
dog.display()

# Calling implemented abstract methods
dog.sound()
dog.movement()


# 5. Attempt to Instantiate Abstract Class
print("\n5. Attempt to Instantiate Abstract Class")

try:
    animal = Animal()
except TypeError as e:
    print("Error:", e)
    print("Reason: Abstract classes cannot be instantiated because abstract methods are incomplete.")


# 7. Real-World Example
class Shape(ABC):

    @abstractmethod
    def area(self):
        pass

    def display(self):
        print("Calculating Area")


class Circle(Shape):

    def __init__(self, radius):
        self.radius = radius

    def area(self):
        return math.pi * self.radius * self.radius


class Rectangle(Shape):

    def __init__(self, length, width):
        self.length = length
        self.width = width

    def area(self):
        return self.length * self.width


print("\n7. Real-World Example")

circle = Circle(5)
circle.display()
print("Circle Area =", circle.area())

rectangle = Rectangle(10, 4)
rectangle.display()
print("Rectangle Area =", rectangle.area())


# 8. Partial Implementation
class Cat(Animal):

    def sound(self):
        print("Cat meows")

    # movement() is not implemented


print("\n8. Partial Implementation")

try:
    cat = Cat()
except TypeError as e:
    print("Error:", e)
    print("Reason: Cat class does not implement all abstract methods.")