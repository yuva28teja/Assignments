# Assignment-15: Dictionaries in Python

# 1. Create a Dictionary
students = {
    101: "Rahul",
    102: "Priya",
    103: "Amit",
    104: "Sneha",
    105: "Kiran"
}

print("1. Initial Dictionary:")
print(students)

# 1.1 Add New Entries
students[106] = "Anjali"
students[107] = "Ravi"

print("\n1.1 After Adding New Entries:")
print(students)

# 1.2 Update Existing Values
students[103] = "Arjun"

print("\n1.2 After Updating Student 103:")
print(students)

# 1.3 Access Values
print("\n1.3 Access Values")
print("Student with ID 102:", students[102])

print("All Student Names:")
for name in students.values():
    print(name)

# 1.4 Iterate Through Dictionary
print("\n1.4 Keys and Values")
for key, value in students.items():
    print(key, ":", value)

# 1.5 Print Only Keys
print("\n1.5 Student IDs:")
for key in students.keys():
    print(key)

# 1.6 Print Only Values
print("\n1.6 Student Names:")
for value in students.values():
    print(value)

# 1.7 Create a Nested Dictionary
student_details = {
    101: {"name": "Rahul", "age": 22},
    102: {"name": "Priya", "age": 21},
    103: {"name": "Arjun", "age": 23}
}

print("\n1.7 Nested Dictionary:")
print(student_details)

# 1.8 Access Nested Values
print("\n1.8 Access Nested Values")
print("Student Name:", student_details[101]["name"])
print("Student Age:", student_details[101]["age"])

# 1.9 Delete Elements

# Delete a specific student using del
del students[107]
print("\nAfter deleting ID 107:")
print(students)

# Remove last inserted item using popitem()
removed_item = students.popitem()
print("\nRemoved last inserted item:", removed_item)
print(students)

# Remove a key using pop()
removed_value = students.pop(102)
print("\nRemoved student with ID 102:", removed_value)
print(students)

# 2. Check Key Existence
print("\n2. Check Key Existence")
student_id = 104

if student_id in students:
    print("Student ID", student_id, "exists.")
else:
    print("Student ID", student_id, "does not exist.")

# 3. Count Entries
print("\n3. Total Number of Students:")
print(len(students))

# 4. Merge Two Dictionaries
students1 = {
    101: "Rahul",
    102: "Priya"
}

students2 = {
    103: "Arjun",
    104: "Sneha"
}

merged_dict = students1 | students2

print("\n4. Merged Dictionary:")
print(merged_dict)

# 5. Dictionary Comprehension
squares = {num: num**2 for num in range(1, 6)}

print("\n5. Dictionary Comprehension:")
print(squares)

# 6. Reverse Dictionary
reverse_dict = {value: key for key, value in students1.items()}

print("\n6. Reverse Dictionary (Name -> ID):")
print(reverse_dict)