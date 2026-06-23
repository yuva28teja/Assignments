# Assignment-5: Class Variables in Python

# 1. Define and Access via Class
class Employee:
    company = "JALA Academy"      # Class Variable

print("1. Access via Class:")
print(Employee.company)


# 2. Access via Object (Instance)
obj = Employee()

print("\n2. Access via Object:")
print(obj.company)


# 3. Modify Class Variable via Instance
obj.company = "Bright IT"

print("\n3. Modify Class Variable via Instance:")
print("Using Instance:", obj.company)
print("Using Class:", Employee.company)


# 4. Modify Class Variable via Class
class Employee2:
    company = "JALA Academy"

obj1 = Employee2()
obj2 = Employee2()

Employee2.company = "Bright IT Career"

print("\n4. Modify Class Variable via Class:")
print("Class:", Employee2.company)
print("Object1:", obj1.company)
print("Object2:", obj2.company)


# 5. Class Variable vs Instance Variable
class Student:
    college = "ABC College"      # Class Variable

    def __init__(self, name):
        self.name = name         # Instance Variable


s1 = Student("Rahul")
s2 = Student("Ankit")

print("\n5. Class Variable vs Instance Variable:")
print("s1 Name:", s1.name)
print("s1 College:", s1.college)

print("s2 Name:", s2.name)
print("s2 College:", s2.college)

# Modify instance variable
s1.name = "Rohan"

# Modify class variable
Student.college = "XYZ College"

print("\nAfter Modification:")
print("s1 Name:", s1.name)
print("s1 College:", s1.college)

print("s2 Name:", s2.name)
print("s2 College:", s2.college)


# 6. Shared Counter Program
class StudentCounter:
    count = 0

    def __init__(self, name):
        self.name = name
        StudentCounter.count += 1


st1 = StudentCounter("Rahul")
st2 = StudentCounter("Ankit")
st3 = StudentCounter("Kiran")

print("\n6. Shared Counter Program:")
print("Total Students:", StudentCounter.count)


# 7. Configuration Setting Example
class Course:
    course_name = "Python Basics"

c1 = Course()
c2 = Course()

print("\n7. Configuration Setting Example:")
print("Before Modification:")
print("c1:", c1.course_name)
print("c2:", c2.course_name)

# Modify using class
Course.course_name = "Advanced Python"

print("\nAfter Modifying Through Class:")
print("c1:", c1.course_name)
print("c2:", c2.course_name)

# Modify using one instance
c1.course_name = "Data Science"

print("\nAfter Modifying Through c1:")
print("c1:", c1.course_name)
print("c2:", c2.course_name)
print("Class:", Course.course_name)