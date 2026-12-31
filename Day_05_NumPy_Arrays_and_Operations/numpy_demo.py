import numpy as np


# SECTION 1: NUMPY ARRAY BASICS

# Task 1: Create a NumPy array
arr = np.array([10, 20, 30, 40, 50])
print("Task 1:", arr)

# Task 2: Create a zero-dimensional array
arr = np.array(100)
print("Task 2:", arr, arr.dtype, arr.ndim)

# Task 3: Create a one-dimensional array
arr = np.arange(1, 11)
print("Task 3:", arr, "dimensions:", arr.ndim, "shape:", arr.shape)

# Task 4: Create a two-dimensional array
arr = np.array([[10, 20, 30], [40, 50, 60]])
print("Task 4:", arr, "dimensions:", arr.ndim)

# Task 5: Create a three-dimensional array
arr = np.array([[[1, 2, 3], [4, 5, 6]], [[7, 8, 9], [10, 11, 12]]])
print("Task 5:", arr, "shape:", arr.shape)

# Task 6: Check array dimensions
arr_1d = np.array([1, 2, 3, 4, 5])
arr_2d = np.array([[1, 2], [3, 4], [5, 6]])
arr_3d = np.array([[[1, 2], [3, 4]], [[5, 6], [7, 8]]])
print("Task 6:", arr_1d.ndim, arr_2d.ndim, arr_3d.ndim)

# Task 7: Check array shapes
arr_1d = np.array([1, 2, 3, 4, 5])
arr_2d = np.array([[1, 2, 3], [4, 5, 6]])
arr_3d = np.array([[[1, 2], [3, 4]], [[5, 6], [7, 8]]])
print("Task 7:", arr_1d.shape, arr_2d.shape, arr_3d.shape)

# Task 8: Employee salary array
salaries = np.array([15000, 20000, 25000, 30000, 35000])
print("Task 8:", salaries, "type:", type(salaries), "dimensions:", salaries.ndim, "shape:", salaries.shape)

# Task 9: Check data types
integer_array = np.array([1, 2, 3])
float_array = np.array([1.5, 2.5, 3.5])
string_array = np.array(["red", "green", "blue"])
print("Task 9:", integer_array.dtype, float_array.dtype, string_array.dtype)

# Task 10: Student marks array
marks = np.array([[75, 80, 85], [65, 70, 75], [88, 91, 84], [92, 86, 89]])
print("Task 10:", marks, "dimensions:", marks.ndim, "shape:", marks.shape, "dtype:", marks.dtype)


# SECTION 2: ARRAY INDEXING AND SLICING

# Task 11: Access array elements
arr = np.array([10, 20, 30, 40, 50, 60])
print("Task 11:", arr[0], arr[2], arr[-1], arr[-2])

# Task 12: Negative indexing
arr = np.arange(10, 110, 10)
print("Task 12:", arr[-3], arr[-2], arr[-1])

# Task 13: Access 2D array rows
arr = np.array([[10, 20, 30], [40, 50, 60], [70, 80, 90]])
print("Task 13:", arr[0], arr[1], arr[2])

# Task 14: Access specific 2D elements
print("Task 14:", arr[0, 1], arr[1, 1], arr[2, 2], arr[2, 0])

# Task 15: Access 3D array blocks
arr = np.array([[[1, 2, 3], [4, 5, 6]], [[7, 8, 9], [10, 11, 12]]])
print("Task 15:", arr[0], arr[1])

# Task 16: Access rows from a 3D array
print("Task 16:", arr[0, 0], arr[0, 1], arr[1, 0], arr[1, 1])

# Task 17: Access specific 3D elements
print("Task 17:", arr[0, 0, 2], arr[0, 1, 1], arr[1, 0, 1], arr[1, 1, 1])

# Task 18: Access the last element
arr = np.array([[[1, 2, 3], [4, 5, 6]], [[7, 8, 9], [10, 11, 12]]])
print("Task 18:", arr[-1, -1, -1])

# Task 19: Reverse a 1D array
arr = np.array([10, 20, 30, 40, 50])
print("Task 19:", arr[::-1])

# Task 20: Reverse a 3D array's block order
arr = np.array([[[1, 2], [3, 4]], [[5, 6], [7, 8]]])
print("Task 20:", arr[::-1])

# Task 21: Select the first row from every block
arr = np.array([
    [[1, 2, 3], [4, 5, 6]],
    [[7, 8, 9], [10, 11, 12]],
    [[13, 14, 15], [16, 17, 18]],
])
print("Task 21:", arr[:, 0, :])

# Task 22: Select the second row from every block
print("Task 22:", arr[:, 1, :])

# Task 23: Select the last row from every block
arr = np.array([
    [[1, 2], [3, 4]],
    [[5, 6], [7, 8]],
    [[9, 10], [11, 12]],
])
print("Task 23:", arr[:, -1, :])

# Task 24: Select all columns except the first
arr = np.array([[10, 20, 30, 40], [50, 60, 70, 80], [90, 100, 110, 120]])
print("Task 24:", arr[:, 1:])

# Task 25: Select multiple columns
print("Task 25:", arr[:, :2], arr[:, -2:], arr[:, 1:3])


# SECTION 3: NUMPY ARRAY OPERATIONS

# Task 26: Python list versus NumPy array
salary = [10000, 15000, 20000]
bonus = [1000, 2000, 3000]
print("Task 26 list addition:", salary + bonus)
print("Task 26 array addition:", np.array(salary) + np.array(bonus))

# Task 27: Employee salary and bonus
salary = np.array([15000, 20000, 25000, 30000])
bonus = np.array([1000, 2000, 3000, 4000])
print("Task 27:", salary + bonus)

# Task 28: Increase employee salary
salaries = np.array([15000, 20000, 25000, 30000, 35000])
print("Task 28:", salaries + 2000)

# Task 29: Monthly sales addition
month1 = np.array([10000, 15000, 20000, 25000])
month2 = np.array([5000, 10000, 15000, 20000])
print("Task 29:", month1 + month2)

# Task 30: Student marks addition
internal_marks = np.array([20, 18, 19, 17])
external_marks = np.array([70, 75, 68, 80])
print("Task 30:", internal_marks + external_marks)

# Task 31: Product price update
prices = np.array([100, 250, 500, 750, 1000])
price_increases = np.array([10, 20, 25, 50, 100])
print("Task 31:", prices + price_increases)

# Task 32: Add a fixed amount to sales
sales = np.array([12000, 15000, 18000, 22000, 25000])
print("Task 32:", sales + 5000)

# Task 33: Compare data types
arr1 = np.array([10, 20, 30, 40])
arr2 = np.array([10.5, 20.5, 30.5, 40.5])
print("Task 33:", arr1.dtype, arr2.dtype)

# Task 34: Salary modification
salaries = np.array([15000, 18000, 20000, 25000, 30000, 35000])
modified_salaries = salaries + 1500
print("Task 34:", salaries, modified_salaries, modified_salaries.dtype, modified_salaries.shape)


# SECTION 4: RESHAPE AND NDMIN

# Task 35: Reshape into 2 rows and 6 columns
arr = np.arange(1, 13).reshape(2, 6)
print("Task 35:", arr)

# Task 36: Reshape into 3 rows and 4 columns
arr = np.arange(1, 13).reshape(3, 4)
print("Task 36:", arr)

# Task 37: Reshape into 4 rows and 3 columns
arr = np.arange(1, 13).reshape(4, 3)
print("Task 37:", arr)

# Task 38: Reshape into 6 rows and 2 columns
arr = np.arange(1, 13).reshape(6, 2)
print("Task 38:", arr)

# Task 39: Reshape into a single column
arr = np.arange(1, 13).reshape(12, 1)
print("Task 39:", arr)

# Task 40: Reshape into a 3D array
arr = np.arange(1, 13).reshape(2, 3, 2)
print("Task 40:", arr, "shape:", arr.shape)

# Task 41: Reshape into different dimensions
arr = np.arange(1, 13)
print("Task 41 (2, 6):", arr.reshape(2, 6))
print("Task 41 (3, 4):", arr.reshape(3, 4))
print("Task 41 (4, 3):", arr.reshape(4, 3))
print("Task 41 (6, 2):", arr.reshape(6, 2))

# Task 42: Reshape into a 3D array with different dimensions
arr = np.arange(1, 13).reshape(1, 4, 3)
print("Task 42:", arr, "shape:", arr.shape, "dimensions:", arr.ndim)

# Task 43: Reshape product data
prices = np.array([100, 150, 200, 250, 300, 350, 400, 450, 500, 550])
print("Task 43 (2, 5):", prices.reshape(2, 5))
print("Task 43 (5, 2):", prices.reshape(5, 2))

# Task 44: Use ndmin
arr_2d = np.array([10, 20, 30, 40, 50], ndmin=2)
arr_3d = np.array([10, 20, 30, 40, 50], ndmin=3)
arr_4d = np.array([10, 20, 30, 40, 50], ndmin=4)
print("Task 44:", arr_2d, "dimensions:", arr_2d.ndim)
print("Task 44:", arr_3d, "dimensions:", arr_3d.ndim)
print("Task 44:", arr_4d, "dimensions:", arr_4d.ndim)


# SECTION 5: ARRAY CONCATENATION AND PRACTICAL EXERCISES

# Task 45: Concatenate two 1D arrays
arr1 = np.array([10, 20, 30])
arr2 = np.array([40, 50, 60])
print("Task 45:", np.concatenate((arr1, arr2)))

# Task 46: Concatenate 2D arrays row-wise
arr1 = np.array([[1, 2, 3], [4, 5, 6]])
arr2 = np.array([[7, 8, 9], [10, 11, 12]])
print("Task 46:", np.concatenate((arr1, arr2), axis=0))

# Task 47: Concatenate 2D arrays column-wise
arr = np.concatenate((arr1, arr2), axis=1)
print("Task 47:", arr, "shape:", arr.shape)

# Task 48: Combine branch sales data
branch1 = np.array([[10000, 15000, 20000], [12000, 16000, 22000]])
branch2 = np.array([[18000, 20000, 25000], [19000, 23000, 28000]])
row_sales = np.concatenate((branch1, branch2), axis=0)
column_sales = np.concatenate((branch1, branch2), axis=1)
print("Task 48 row-wise:", row_sales, "shape:", row_sales.shape)
print("Task 48 column-wise:", column_sales, "shape:", column_sales.shape)

# Task 49: Combine student records
class_a = np.array([[75, 80, 85], [65, 70, 75]])
class_b = np.array([[85, 90, 95], [70, 75, 80]])
students = np.concatenate((class_a, class_b), axis=0)
print("Task 49:", students, "dimensions:", students.ndim, "shape:", students.shape)
print("Task 49 first student:", students[0])

# Task 50: Employee salary management
hr_salary = np.array([[15000, 20000, 25000], [18000, 22000, 27000]])
it_salary = np.array([[30000, 35000, 40000], [32000, 38000, 45000]])
print("Task 50 HR salaries:", hr_salary)
print("Task 50 IT salaries:", it_salary)
combined_salary = np.concatenate((hr_salary, it_salary), axis=0)
print("Task 50 combined salaries:", combined_salary)
print("Task 50 shape:", combined_salary.shape, "dimensions:", combined_salary.ndim)
updated_salary = combined_salary + 2000
print("Task 50 updated salaries:", updated_salary)
print("Task 50 updated IT salaries:", updated_salary[2:])
hr_salary_3d = hr_salary.reshape(1, 2, 3)
print("Task 50 HR salaries as 3D:", hr_salary_3d)
print("Task 50 final salary dtype:", updated_salary.dtype)
