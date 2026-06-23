# Assignment-7: Inheritance & Polymorphism in Python

# 1 & 2. Create Class Hierarchy and Define Methods

class A:
    def __init__(self):
        print("Constructor of A")
        self.value = "Value from A"

    def method_a1(self):
        print("Method A1")

    def method_a2(self):
        print("Method A2")

    def common_method(self):
        print("Common Method in A")


class B(A):
    def __init__(self):
        super().__init__()
        print("Constructor of B")
        self.value = "Value from B"

    def method_b1(self):
        print("Method B1")

    def method_b2(self):
        print("Method B2")

    def common_method(self):
        super().common_method()
        print("Common Method overridden in B")


class C(B):
    def __init__(self):
        super().__init__()
        print("Constructor of C")
        self.value = "Value from C"

    def method_c1(self):
        print("Method C1")

    def method_c2(self):
        print("Method C2")

    def common_method(self):
        super().common_method()
        print("Common Method overridden in C")


# 3. Object Creation and Method Calls

print("----- Object of A -----")
objA = A()
objA.method_a1()
objA.method_a2()
objA.common_method()

print("\n----- Object of B -----")
objB = B()
objB.method_a1()
objB.method_a2()
objB.method_b1()
objB.method_b2()
objB.common_method()

print("\n----- Object of C -----")
objC = C()
objC.method_a1()
objC.method_a2()
objC.method_b1()
objC.method_b2()
objC.method_c1()
objC.method_c2()
objC.common_method()


# 4. Runtime Polymorphism
print("\n----- Runtime Polymorphism -----")

ref = B()     # A reference pointing to B object
ref.common_method()

print()

ref = C()     # A reference pointing to C object
ref.common_method()


# 5. Access Parent Method using super()
print("\n----- super() Demonstration -----")
objB.common_method()
print()
objC.common_method()


# 6. Instance Variables Behavior
print("\n----- Instance Variables -----")

objA = A()
objB = B()
objC = C()

print("A value:", objA.value)
print("B value:", objB.value)
print("C value:", objC.value)

# superclass reference
ref = C()
print("Superclass reference pointing to C object:", ref.value)


# 7. Constructor Execution Order
print("\n----- Constructor Execution Order -----")
objC = C()

# Output Order:
# Constructor of A
# Constructor of B
# Constructor of C


# 8. Real-World Example

class Vehicle:
    def start_engine(self):
        print("Vehicle engine started")


class Car(Vehicle):
    def start_engine(self):
        super().start_engine()
        print("Car engine started")


class ElectricCar(Car):
    def start_engine(self):
        super().start_engine()
        print("Electric car motor started silently")


print("\n----- Vehicle Example -----")

v = Vehicle()
c = Car()
e = ElectricCar()

v.start_engine()

print()

c.start_engine()

print()

e.start_engine()