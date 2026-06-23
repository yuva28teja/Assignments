# Sample List
arr = [10, 20, 30, 40, 20, 50, 60, 30]

# 1. Sum of Elements
def sum_elements(lst):
    total = 0
    for i in lst:
        total += i
    return total

print("1. Sum =", sum_elements(arr))


# 2. Average of Elements
def average_elements(lst):
    return sum_elements(lst) / len(lst)

print("2. Average =", average_elements(arr))


# 3. Find Index of an Element
element = 40
if element in arr:
    print("3. Index of", element, "=", arr.index(element))
else:
    print("3. Element not found")


# 4. Check Element Presence
def contains_value(lst, value):
    return value in lst

print("4. Contains 50:", contains_value(arr, 50))


# 5. Remove an Element
def remove_element(lst, value):
    if value in lst:
        lst.remove(value)
    return lst

print("5. After removing 20:", remove_element(arr.copy(), 20))


# 6. Copy a List
def copy_list(lst):
    new_list = []
    for i in lst:
        new_list.append(i)
    return new_list

print("6. Copied List:", copy_list(arr))


# 7. Insert Element at Position
def insert_element(lst, index, value):
    lst.insert(index, value)
    return lst

print("7. Insert 99 at index 2:", insert_element(arr.copy(), 2, 99))


# 8. Find Minimum and Maximum
def min_max(lst):
    return min(lst), max(lst)

minimum, maximum = min_max(arr)
print("8. Minimum =", minimum)
print("   Maximum =", maximum)


# 9. Reverse a List
def reverse_list(lst):
    return lst[::-1]

print("9. Reversed List:", reverse_list(arr))


# 10. Find Duplicate Elements
def find_duplicates(lst):
    duplicates = []
    for i in lst:
        if lst.count(i) > 1 and i not in duplicates:
            duplicates.append(i)
    return duplicates

print("10. Duplicate Elements:", find_duplicates(arr))


# 11. Count Even and Odd Numbers
def count_even_odd(lst):
    even = 0
    odd = 0

    for i in lst:
        if i % 2 == 0:
            even += 1
        else:
            odd += 1

    return even, odd

even_count, odd_count = count_even_odd(arr)
print("11. Even Count =", even_count)
print("    Odd Count =", odd_count)


# 12. Common Elements Between Two Lists
list1 = [10, 20, 30, 40]
list2 = [30, 40, 50, 60]

common = []
for i in list1:
    if i in list2:
        common.append(i)

print("12. Common Elements:", common)


# 13. Remove Duplicates
def remove_duplicates(lst):
    unique = []
    for i in lst:
        if i not in unique:
            unique.append(i)
    return unique

print("13. Without Duplicates:", remove_duplicates(arr))


# 14. Second Largest Element
def second_largest(lst):
    unique = remove_duplicates(lst)
    unique.sort()
    return unique[-2]

print("14. Second Largest =", second_largest(arr))


# 15. Difference Between Max and Min
def difference_max_min(lst):
    return max(lst) - min(lst)

print("15. Difference =", difference_max_min(arr))


# 16. Check for Specific Elements
def check_12_23(lst):
    return 12 in lst and 23 in lst

print("16. Contains both 12 and 23:", check_12_23(arr))


# 17. Unique Elements Only
def unique_elements(lst):
    unique = []
    for i in lst:
        if lst.count(i) == 1:
            unique.append(i)
    return unique

print("17. Unique Elements:", unique_elements(arr))


# 18. Frequency Count
def frequency_count(lst):
    freq = {}

    for i in lst:
        if i in freq:
            freq[i] += 1
        else:
            freq[i] = 1

    return freq

print("18. Frequency Count:", frequency_count(arr))


# 19. Sort List Without sort() or sorted()
def manual_sort(lst):
    n = len(lst)

    for i in range(n):
        for j in range(i + 1, n):
            if lst[i] > lst[j]:
                lst[i], lst[j] = lst[j], lst[i]

    return lst

print("19. Sorted List:", manual_sort(arr.copy()))


# 20. Merge Two Lists Without Duplicates
list1 = [1, 2, 3, 4]
list2 = [3, 4, 5, 6]

merged = []

for i in list1 + list2:
    if i not in merged:
        merged.append(i)

print("20. Merged List Without Duplicates:", merged)