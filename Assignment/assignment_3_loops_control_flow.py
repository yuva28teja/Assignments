

# 1. Print a Message Multiple Times
print("1. Bright IT Career 10 Times")
for i in range(10):
    print("Bright IT Career")


# 2. Print Numbers Using While Loop
print("\n2. Numbers from 1 to 20")
i = 1
while i <= 20:
    print(i, end=" ")
    i += 1


# 3. Equal and Not Equal Check
print("\n\n3. Equal and Not Equal Check")
a = int(input("Enter first number: "))
b = int(input("Enter second number: "))

if a == b:
    print("Numbers are equal")
if a != b:
    print("Numbers are not equal")


# 4. Odd and Even Numbers from 1 to 50
print("\n4. Even Numbers:")
for i in range(1, 51):
    if i % 2 == 0:
        print(i, end=" ")

print("\n\nOdd Numbers:")
for i in range(1, 51):
    if i % 2 != 0:
        print(i, end=" ")


# 5. Largest Among Three Numbers
print("\n\n5. Largest Among Three Numbers")
a = int(input("Enter first number: "))
b = int(input("Enter second number: "))
c = int(input("Enter third number: "))

if a >= b and a >= c:
    print("Largest =", a)
elif b >= a and b >= c:
    print("Largest =", b)
else:
    print("Largest =", c)


# 6. Even Numbers Between 10 and 20
print("\n6. Even Numbers Between 10 and 20")
i = 10
while i <= 20:
    if i % 2 == 0:
        print(i, end=" ")
    i += 1


# 7. Armstrong Number
print("\n\n7. Armstrong Number Check")
num = int(input("Enter a number: "))
temp = num
digits = len(str(num))
sum = 0

while temp > 0:
    digit = temp % 10
    sum += digit ** digits
    temp //= 10

if sum == num:
    print(num, "is an Armstrong number")
else:
    print(num, "is not an Armstrong number")


# 8. Prime Number Check
print("\n8. Prime Number Check")
num = int(input("Enter a number: "))

if num > 1:
    for i in range(2, num):
        if num % i == 0:
            print(num, "is not a prime number")
            break
    else:
        print(num, "is a prime number")
else:
    print(num, "is not a prime number")


# 9. Palindrome Check
print("\n9. Palindrome Number Check")
num = int(input("Enter a number: "))
temp = num
reverse = 0

while temp > 0:
    digit = temp % 10
    reverse = reverse * 10 + digit
    temp //= 10

if num == reverse:
    print(num, "is a palindrome")
else:
    print(num, "is not a palindrome")


# 10. Even or Odd
print("\n10. Even or Odd")
num = int(input("Enter a number: "))

if num % 2 == 0:
    print("Even")
else:
    print("Odd")


# 11. Gender Identification
print("\n11. Gender Identification")
gender = input("Enter M or F: ")

if gender == 'M' or gender == 'm':
    print("Male")
elif gender == 'F' or gender == 'f':
    print("Female")
else:
    print("Invalid Input")


# 12. Multiplication Table Generator
print("\n12. Multiplication Table")
num = int(input("Enter a number: "))

for i in range(1, 11):
    print(f"{num} x {i} = {num*i}")


# 13. Count Digits in a Number
print("\n13. Count Digits")
num = int(input("Enter a number: "))

count = 0
temp = abs(num)

if temp == 0:
    count = 1
else:
    while temp > 0:
        count += 1
        temp //= 10

print("Number of digits =", count)