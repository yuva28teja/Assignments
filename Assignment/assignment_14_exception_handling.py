# Assignment-14: Exception Handling in Python

# 1. Generate an Exception
print("1. Generate an Exception")
# Uncomment the next line to see runtime error
# result = 10 / 0


# 2. Handle the Exception
print("\n2. Handle the Exception")
try:
    result = 10 / 0
except ZeroDivisionError:
    print("Cannot divide by zero.")


# 3. Multiple Except Blocks
print("\n3. Multiple Except Blocks")
try:
    num1 = int(input("Enter numerator: "))
    num2 = int(input("Enter denominator: "))
    result = num1 / num2
    print("Result =", result)
except ZeroDivisionError:
    print("Error: Division by zero is not allowed.")
except ValueError:
    print("Error: Please enter valid integers.")


# 4. Raise an Exception Manually
print("\n4. Raise an Exception Manually")

def check_age(age):
    if age < 18:
        raise Exception("Age must be 18 or above.")
    print("Eligible.")

try:
    check_age(16)
except Exception as e:
    print(e)


# 5. Function That Raises Exception
print("\n5. Function That Raises Exception")

def always_error():
    raise Exception("This function always raises an exception.")

# Without handling
# always_error()

# With handling
try:
    always_error()
except Exception as e:
    print("Handled:", e)


# 6. Create Your Own Exception
print("\n6. Custom Exception")

class InsufficientBalanceError(Exception):
    pass

balance = 5000
withdraw_amount = 7000

try:
    if withdraw_amount > balance:
        raise InsufficientBalanceError("Insufficient balance.")
    balance -= withdraw_amount
except InsufficientBalanceError as e:
    print(e)


# 7. Using finally
print("\n7. Using finally")

file = None
try:
    file = open("sample.txt", "w")
    file.write("Hello Python")
    print("Data written successfully.")
except Exception as e:
    print(e)
finally:
    if file:
        file.close()
        print("File closed.")


# 8. File Not Found
print("\n8. File Not Found")

try:
    file = open("unknown.txt", "r")
except FileNotFoundError:
    print("File does not exist.")


# 9. Type Error
print("\n9. Type Error")

try:
    result = 10 + "20"
except TypeError:
    print("Cannot add integer and string.")


# 10. Attribute Error
print("\n10. Attribute Error")

try:
    num = 10
    num.append(5)
except AttributeError:
    print("Attribute does not exist.")


# 11. Index Error
print("\n11. Index Error")

numbers = [10, 20, 30]

try:
    print(numbers[5])
except IndexError:
    print("Invalid index.")


# 12. Use else Block
print("\n12. else Block")

try:
    a = 20
    b = 5
    result = a / b
except ZeroDivisionError:
    print("Division by zero.")
else:
    print("Division successful.")
    print("Result =", result)


# 13. Logging Errors
print("\n13. Logging Errors")

import logging

logging.basicConfig(
    filename="error.log",
    level=logging.ERROR,
    format="%(asctime)s - %(levelname)s - %(message)s"
)

try:
    value = 10 / 0
except ZeroDivisionError as e:
    logging.error("Division error occurred: %s", e)
    print("Error logged into error.log file.")


# 14. Input Validation System
print("\n14. Input Validation System")

while True:
    try:
        number = int(input("Enter an integer: "))
        print("You entered:", number)
        break
    except ValueError:
        print("Invalid input. Please enter a valid integer.")