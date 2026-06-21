# print your name
print("Yuvateja Jagati")

#comments in python

# This is a single line comment

print("# this is a single line comment")
print(" ''' this is a multi line comment ''' ")

#data types
Int=int(input())
Float=float(input())
String=input()
Boolean=bool(input())

print("Integer:",Int)
print("Float:",Float)
print("String:",String)
print("Boolean:",Boolean)

# local vs global variables

# Global variable
x = 10

def demonstrate_scope():
    global x  # Refers to the global variable x

    # Local variable with the same name (before modifying global)
    local_x = 20

    print("Local variable x:", local_x)
    print("Global variable x before modification:", x)

    # Modify the global variable
    x = 30

    print("Global variable x after modification:", x)

# Main program
print("Global variable before function call:", x)

demonstrate_scope()

print("Global variable after function call:", x)


#Type casting 

# Assigning an integer
value = 100
print("Value:", value)
print("Type:", type(value))

# Assigning a float
value = 10.5
print("\nValue:", value)
print("Type:", type(value))

# Assigning a string
value = "Hello Python"
print("\nValue:", value)
print("Type:", type(value))

# Assigning a boolean
value = True
print("\nValue:", value)
print("Type:", type(value))

# Assigning a list
value = [1, 2, 3]
print("\nValue:", value)
print("Type:", type(value))



# user input
# Taking user input
name = input("Enter your name: ")
age = int(input("Enter your age: "))

# Displaying the information
print("\nUser Details")
print("Name:", name)
print("Age:", age)
