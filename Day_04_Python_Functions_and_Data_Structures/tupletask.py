# Task 1 - 10/12/2026
numbers = (10, 20, 30, 40, 50)
print(numbers)

# Task 2 - 10/12/2026
numbers = (10, 20, 30, 40, 50)
print("First element:", numbers[0])
print("Last element:", numbers[-1])

# Task 3 - 10/12/2026
numbers = (10, 20, 30, 20, 40, 20)
print("Count of 20:", numbers.count(20))

# Task 4 - 10/12/2026
numbers = (10, 20, 30, 40, 50)
print("Length of tuple:", len(numbers))

# Task 5 - 10/12/2026
numbers = (10, 20, 30, 40, 50)
temp_list = list(numbers)
temp_list.append(60)
print("Updated list:", temp_list)

# Task 6 - 10/12/2026
numbers = (10, 20, 30, 40, 50)
print("Max value:", max(numbers))
print("Min value:", min(numbers))

# Task 7 - 10/12/2026
numbers = (10, 20, 30, 40, 50)
print("Sum of elements:", sum(numbers))

# Task 8 - 10/12/2026
numbers = (10, 20, 30, 40, 50)
if 30 in numbers:
    print("30 exists in the tuple")
else:
    print("30 does not exist in the tuple")


# Task 9 - 10/12/2026
person = ("Om", 20, "Engineering")
name, age, course = person
print("Name:", name)
print("Age:", age)
print("Course:", course)


# Task 10 - 10/12/2026
nested_tuple = ((1, 2), (3, 4), (5, 6))
print("First inner tuple:", nested_tuple[0])
print("Element from second inner tuple:", nested_tuple[1][1])
for item in nested_tuple:
    for value in item:
        print(value)