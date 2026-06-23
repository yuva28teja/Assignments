# Assignment-11 : File Handling in Python

import os
from datetime import datetime

# -------------------------------------------------
# 1. Read a Text File
# -------------------------------------------------
print("1. Read a Text File")
with open("sample.txt", "r") as file:
    content = file.read()
    print(content)

# -------------------------------------------------
# 2. Write to a Text File
# -------------------------------------------------
print("\n2. Write to a Text File")

text = input("Enter text to write: ")

# Write mode (overwrites existing content)
with open("output.txt", "w") as file:
    file.write(text)

# Append mode
append_text = input("Enter text to append: ")

with open("output.txt", "a") as file:
    file.write("\n" + append_text)

print("Data written and appended successfully.")

# -------------------------------------------------
# 3. Read File Using File Object (Stream)
# -------------------------------------------------
print("\n3. Read File Using read(), readline(), readlines()")

with open("sample.txt", "r") as file:
    print("\nUsing read():")
    print(file.read())

with open("sample.txt", "r") as file:
    print("\nUsing readline():")
    print(file.readline())
    print(file.readline())

with open("sample.txt", "r") as file:
    print("\nUsing readlines():")
    print(file.readlines())

# -------------------------------------------------
# 4. Random Access File Reading
# -------------------------------------------------
print("\n4. Random Access File Reading")

with open("sample.txt", "r") as file:
    file.seek(10)
    print("Content from position 10:")
    print(file.read())

# -------------------------------------------------
# 5. Read from a Specific Index
# -------------------------------------------------
print("\n5. Read from a Specific Index")

index = int(input("Enter starting index: "))
count = int(input("Enter number of characters to read: "))

with open("sample.txt", "r") as file:
    file.seek(index)
    data = file.read(count)
    print("Characters read:", data)

# -------------------------------------------------
# 6. Check File Permissions
# -------------------------------------------------
print("\n6. Check File Permissions")

filename = "sample.txt"

if os.access(filename, os.R_OK):
    print("Read permission available")
else:
    print("Read permission not available")

if os.access(filename, os.W_OK):
    print("Write permission available")
else:
    print("Write permission not available")

# -------------------------------------------------
# 7. Count Words, Lines, and Characters
# -------------------------------------------------
print("\n7. Count Words, Lines, and Characters")

with open("sample.txt", "r") as file:
    content = file.read()

characters = len(content)
words = len(content.split())

with open("sample.txt", "r") as file:
    lines = len(file.readlines())

print("Number of lines =", lines)
print("Number of words =", words)
print("Number of characters =", characters)

# -------------------------------------------------
# 8. Copy File Content
# -------------------------------------------------
print("\n8. Copy File Content")

with open("source.txt", "r") as source:
    data = source.read()

with open("destination.txt", "w") as destination:
    destination.write(data)

print("File copied successfully.")

# -------------------------------------------------
# 9. Append Data with Timestamp
# -------------------------------------------------
print("\n9. Append Data with Timestamp")

message = input("Enter message: ")

current_time = datetime.now()

with open("log.txt", "a") as file:
    file.write(f"\n[{current_time}] {message}")

print("Data appended with timestamp successfully.")