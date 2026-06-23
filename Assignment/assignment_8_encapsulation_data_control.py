# Assignment-8: Encapsulation & Data Control in Python

# 1. Create a Simple Class
class Student:
    def __init__(self):
        self.name = ""
        self.age = 0

    def set_values(self, name, age):
        self.name = name
        self.age = age

    def get_values(self):
        print("Name:", self.name)
        print("Age:", self.age)


s1 = Student()
s1.set_values("Rahul", 22)
print("1. Simple Class")
s1.get_values()


# 2. Validation Using Methods
class StudentValidation:
    def __init__(self):
        self.name = ""
        self.age = 0

    def set_values(self, name, age):
        self.name = name
        if age > 0:
            self.age = age
        else:
            print("Invalid age! Age must be greater than 0.")

    def get_values(self):
        print("Name:", self.name)
        print("Age:", self.age)


s2 = StudentValidation()
print("\n2. Validation Using Methods")
s2.set_values("Ankit", 25)
s2.get_values()


# 3. Property Decorator
class StudentProperty:
    def __init__(self, age):
        self._age = age

    @property
    def age(self):
        return self._age

    @age.setter
    def age(self, value):
        if value > 0:
            self._age = value
        else:
            print("Invalid age!")

print("\n3. Property Decorator")
sp = StudentProperty(20)
print("Age:", sp.age)

sp.age = 30
print("Updated Age:", sp.age)


# 4. Read-Only Property
class Employee:
    def __init__(self, emp_id):
        self._id = emp_id

    @property
    def id(self):
        return self._id


print("\n4. Read-Only Property")
emp = Employee(101)
print("Employee ID:", emp.id)


# 5. Bank Account System
class BankAccount:
    def __init__(self, holder, balance):
        self.account_holder = holder
        self.balance = balance

    def deposit(self, amount):
        self.balance += amount
        print("Deposited:", amount)

    def withdraw(self, amount):
        if amount <= self.balance:
            self.balance -= amount
            print("Withdrawn:", amount)
        else:
            print("Insufficient balance")

    def show_balance(self):
        print("Current Balance:", self.balance)


print("\n5. Bank Account System")
acc = BankAccount("Rahul", 5000)
acc.deposit(2000)
acc.withdraw(3000)
acc.withdraw(6000)
acc.show_balance()


# 6. Internal Variables
class Demo:
    def __init__(self):
        self.public_var = "Public Variable"
        self._internal_var = "Internal Variable"


print("\n6. Internal Variables")
d = Demo()
print("Public:", d.public_var)
print("Internal:", d._internal_var)  # Accessible but should not be used directly


# 7. Computed Property
class Rectangle:
    def __init__(self, length, width):
        self.length = length
        self.width = width

    @property
    def area(self):
        return self.length * self.width


print("\n7. Computed Property")
rect = Rectangle(10, 5)
print("Area:", rect.area)


# 8. Password Validation System
class PasswordSystem:
    def __init__(self):
        self._password = ""

    @property
    def password(self):
        return "********"

    @password.setter
    def password(self, pwd):
        has_digit = False

        for ch in pwd:
            if ch.isdigit():
                has_digit = True
                break

        if len(pwd) >= 8 and has_digit:
            self._password = pwd
            print("Password set successfully")
        else:
            print("Invalid password!")
            print("Password must be at least 8 characters and contain a number.")


print("\n8. Password Validation System")
p = PasswordSystem()
p.password = "Python123"
print("Stored Password:", p.password)