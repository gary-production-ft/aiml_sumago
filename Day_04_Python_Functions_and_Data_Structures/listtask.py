# Task 1 - 10/12/2026
my_list = [10, 20, 30, 40, 50]
print("Third element:", my_list[2])
print("List length:", len(my_list))
if len(my_list) == 0:
    print("List is empty")
else:
    print("List is not empty")



# Task 2 - 10/12/2026
my_list = [10, 20, 30, 40, 50]

my_list[1] = 200
print("After changing second element:", my_list)
my_list.append(600)
print("After appending 600:", my_list)
my_list.insert(2, 300)
print("After inserting 300 at index 2:", my_list)
my_list.remove(600)
print("After removing 600:", my_list)
my_list.pop(0)
print("After removing index 0:", my_list)



# Task 3 - 10/12/2026
my_list = [10, 20, 30, 40, 50]
total = sum(my_list)
average = total / len(my_list)

print("Sum:", total)
print("Average:", average)


# Task 4 - 10/12/2026
numbers = [8, 2, 15, 1, 9]
largest = max(numbers)
smallest = min(numbers)
print("Largest:", largest)
print("Smallest:", smallest)

# Task 5 - 10/12/2026
sports = ['Cricket', 'Football', 'Hockey', 'Football', 'Tennis']
football_count = sports.count('Football')
print("Football count:", football_count)

# Task 6 - 10/12/2026
list_a = [1, 2]
list_b = [3, 4]
combined_list = list_a + list_b
print("Combined list:", combined_list)

# Task 7 - 10/12/2026
list1 = [10, 20, [300, 400, [5000, 6000], 500], 30, 40]
list1[2][2].append(7000)
print("Updated list:", list1)


# Task 8 - 10/12/2026
num = [23, 34, 'hello', 32, 56]
count = len(num)
print("Number of items:", count)

# Task 9 - 10/12/2026
num = [23, 34, 'hello', 32, 56]
reversed_list = num[::-1]
print("Reversed list:", reversed_list)


# Task 10 - 10/12/2026
list1 = [5, 10, 15, 20, 25, 50, 20]
if 20 in list1:
    index = list1.index(20)
    list1[index] = 200
print("Updated list:", list1)

