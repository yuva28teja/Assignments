# Assignment-6: Strings in Python

import re

# 1. Creating Strings in Different Ways
str1 = 'Hello'
str2 = "Python"
str3 = '''Welcome to JALA Academy'''

print("1. Different Strings:")
print(str1)
print(str2)
print(str3)


# 2. String Concatenation
s1 = "Hello"
s2 = " World"
result = s1 + s2
print("\n2. Concatenated String:", result)


# 3. Length of a String
text = "Python Programming"
print("\n3. Length of String:", len(text))


# 4. Extract Substring
text = "Python Programming"
substring = text[0:6]
print("\n4. Substring:", substring)


# 5. Search in String
text = "Python Programming"

print("\n5. Search in String")
print("find('Program'):", text.find("Program"))

try:
    pos = text.index("Program")
    print("index('Program'):", pos)
except ValueError:
    print("Substring not found")

# Not found case
print("find('Java'):", text.find("Java"))

try:
    print(text.index("Java"))
except ValueError:
    print("Substring 'Java' not found")


# 6. Compare Strings
a = "Python"
b = "Java"

print("\n6. Compare Strings")
print("a == b :", a == b)
print("a != b :", a != b)


# 7. startswith() and endswith()
text = "Python Programming"

print("\n7. startswith() and endswith()")
print(text.startswith("Python"))
print(text.endswith("ing"))


# 8. Lexicographical Comparison
str1 = "Apple"
str2 = "Banana"

print("\n8. Lexicographical Comparison")

if str1 < str2:
    print(str2, "is greater")
elif str1 > str2:
    print(str1, "is greater")
else:
    print("Both strings are equal")


# 9. Trim Whitespaces
text = "   Hello Python   "

print("\n9. Before strip():", text)
print("After strip():", text.strip())


# 10. Replace Characters
text = "I like Java"
new_text = text.replace("Java", "Python")

print("\n10. Replace String")
print(new_text)


# 11. Split a String
text = "Apple,Banana,Mango"

print("\n11. Split String")
print(text.split(","))


# 12. Convert Integer to String
num = 100
str_num = str(num)

print("\n12. Integer to String")
print("Value:", str_num)
print("Type:", type(str_num))


# 13. Uppercase and Lowercase
text = "Python Programming"

print("\n13. Uppercase and Lowercase")
print("Upper:", text.upper())
print("Lower:", text.lower())


# 14. Pattern Matching using re module
email = "abc@gmail.com"
digit_string = "12345"

print("\n14. Pattern Matching")

email_pattern = r'^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$'

if re.match(email_pattern, email):
    print(email, "is a valid email")
else:
    print(email, "is not a valid email")

if re.fullmatch(r'\d+', digit_string):
    print(digit_string, "contains only digits")
else:
    print(digit_string, "contains other characters")


# 15. Count Vowels and Consonants
text = "Python Programming"

vowels = 0
consonants = 0

for ch in text.lower():
    if ch.isalpha():
        if ch in "aeiou":
            vowels += 1
        else:
            consonants += 1

print("\n15. Count Vowels and Consonants")
print("Vowels:", vowels)
print("Consonants:", consonants)


# 16. Reverse a String
text = "Python"

reverse_text = text[::-1]

print("\n16. Reverse String")
print("Original String:", text)
print("Reversed String:", reverse_text)