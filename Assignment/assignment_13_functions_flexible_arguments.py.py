# Assignment-13: Functions & Flexible Arguments in Python

# 1. Function with Parameters
def add_numbers(num1, num2):
    return num1 + num2

print("1. Sum =", add_numbers(10, 20))


# 2. Default Parameters
def greet(name, message="Hello"):
    print(f"{message}, {name}!")

print("\n2. Default Parameters")
greet("John")
greet("Alice", "Good Morning")


# 3. Keyword Arguments Usage
def person_info(name, age, city):
    print(f"Name: {name}, Age: {age}, City: {city}")

print("\n3. Keyword Arguments")
person_info(name="Rahul", age=25, city="Hyderabad")
person_info(city="Delhi", name="Priya", age=22)
person_info(age=30, city="Mumbai", name="Amit")


# 4. Using *args
def sum_numbers(*args):
    return sum(args)

print("\n4. Using *args")
print("Sum =", sum_numbers(10, 20, 30, 40, 50))


# 5. Using **kwargs
def display_details(**kwargs):
    print("\n5. Using **kwargs")
    for key, value in kwargs.items():
        print(f"{key} : {value}")

display_details(Name="Ravi", Age=24, City="Chennai", Profession="Engineer")


# 6. Flexible Function
def process_input(value):
    print("\n6. Flexible Function")
    if isinstance(value, (int, float)):
        print("Square =", value ** 2)
    elif isinstance(value, str):
        print("Uppercase =", value.upper())
    else:
        print("Unsupported data type")

process_input(7)
process_input("python")


# 7. Advanced Function
def calculate_price(base_price=100, *items, **kwargs):
    total = base_price + sum(items)

    discount = kwargs.get("discount", 0)
    total -= discount

    print("\n7. Advanced Function")
    print("Base Price :", base_price)
    print("Additional Items Total :", sum(items))
    print("Discount :", discount)
    print("Final Price :", total)

calculate_price(500, 100, 50, 150, discount=75)


# 8. Lambda Functions
add = lambda a, b: a + b
square = lambda x: x * x

print("\n8. Lambda Functions")
print("Addition =", add(5, 7))
print("Square =", square(8))


# 9. Map Function
numbers = [1, 2, 3, 4, 5]
squared_numbers = list(map(lambda x: x ** 2, numbers))

print("\n9. Map Function")
print("Original List :", numbers)
print("Squared List :", squared_numbers)


# 10. Filter Function
numbers = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]
even_numbers = list(filter(lambda x: x % 2 == 0, numbers))

print("\n10. Filter Function")
print("Original List :", numbers)
print("Even Numbers :", even_numbers)