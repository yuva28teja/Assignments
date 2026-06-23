# Assignment-12: Constructors in Python

# ---------------------------------------------------
# 1. Default and Parameterized Constructors
# ---------------------------------------------------
print("1. Default and Parameterized Constructors")

class Student:
    def __init__(self, name="Unknown", age=0):
        self.name = name
        self.age = age

    def display(self):
        print("Name:", self.name, "Age:", self.age)

# Objects with different arguments
s1 = Student()                 # Default constructor
s2 = Student("Yuva")           # One argument
s3 = Student("Rahul", 22)      # Two arguments

s1.display()
s2.display()
s3.display()


# ---------------------------------------------------
# 2. Calling Parent Constructor
# ---------------------------------------------------
print("\n2. Calling Parent Constructor")

class Parent:
    def __init__(self, pname):
        self.pname = pname
        print("Parent Constructor Called")

class Child(Parent):
    def __init__(self, pname, cname):
        super().__init__(pname)
        self.cname = cname
        print("Child Constructor Called")

    def display(self):
        print("Parent Name:", self.pname)
        print("Child Name:", self.cname)

c = Child("Ramesh", "Suresh")
c.display()


# ---------------------------------------------------
# 3. Simulating Access Levels
# ---------------------------------------------------
print("\n3. Simulating Access Levels")

class Demo:
    def __init__(self):
        self.public_var = "Public Variable"
        self._protected_var = "Protected Variable"
        self.__private_var = "Private Variable"

    def show_private(self):
        print("Private Variable:", self.__private_var)

obj = Demo()

# Public
print("Public:", obj.public_var)

# Protected
print("Protected:", obj._protected_var)

# Private (Access through method)
obj.show_private()

# Name mangling
print("Private using name mangling:", obj._Demo__private_var)


# ---------------------------------------------------
# 4. Constructor Attributes Concept
# ---------------------------------------------------
print("\n4. Constructor Attributes Concept")

class Car:
    def __init__(self, brand, model, price):
        self.brand = brand
        self.model = model
        self.price = price

car1 = Car("Toyota", "Camry", 3000000)

print("Brand:", car1.brand)
print("Model:", car1.model)
print("Price:", car1.price)

print("All Attributes:", car1.__dict__)


# ---------------------------------------------------
# 5. Using __str__() for Better Output
# ---------------------------------------------------
print("\n5. Using __str__()")

class Book:
    def __init__(self, title, author):
        self.title = title
        self.author = author

    def __str__(self):
        return f"Title: {self.title}, Author: {self.author}"

b1 = Book("Python Basics", "James")
print(b1)


# ---------------------------------------------------
# 6. Constructor with *args
# ---------------------------------------------------
print("\n6. Constructor with *args")

class Numbers:
    def __init__(self, *args):
        self.values = args

    def display(self):
        print("Values:", self.values)

n1 = Numbers(10, 20, 30)
n2 = Numbers(1, 2, 3, 4, 5)

n1.display()
n2.display()


# ---------------------------------------------------
# 7. Real-World Example - Employee Class
# ---------------------------------------------------
print("\n7. Employee Class")

class Employee:
    def __init__(self, name, emp_id, salary):
        self.name = name
        self.emp_id = emp_id
        self.salary = salary

    def display(self):
        print("Employee Name:", self.name)
        print("Employee ID:", self.emp_id)
        print("Salary:", self.salary)
        print()

emp1 = Employee("Yuva", 101, 50000)
emp2 = Employee("Rahul", 102, 60000)
emp3 = Employee("Priya", 103, 55000)

emp1.display()
emp2.display()
emp3.display()