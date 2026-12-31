import pandas as pd

# Learning date: 23-12-2026

# SECTION A: PANDAS SERIES

# Q1: Import Pandas using an alias
print("Q1: Pandas imported as pd")

# Q2: Create a Series using a list
s = pd.Series([10, 20, 30, 40, 50])
print("Q2:", s)

# Q3: Create a Series using a tuple
s = pd.Series((1, 2, 3, 4, 5))
print("Q3:", s)

# Q4: Create a Series with custom indexes
s = pd.Series([10, 20, 30, 40, 50], index=["A", "B", "C", "D", "E"])
print("Q4:", s)

# Q5: Access the third element using its custom index
print("Q5:", s["C"])

# Q6: Create a Series using a dictionary
person = {"name": "Rahul", "city": "Nashik", "course": "AIML"}
s = pd.Series(person)
print("Q6:", s)

# Q7: Find the shape of a Series
print("Q7:", s.shape)


# SECTION B: PANDAS DATAFRAME

# Q8: Create a dictionary using the student data
student_data = {
    "Name": ["Rahul", "Aman", "Priya", "Neha", "Rohit"],
    "City": ["Nashik", "Pune", "Mumbai", "Nashik", "Pune"],
    "Course": ["AIML", "DA", "AIML", "DA", "AIML"],
    "Marks": [85, 90, 75, 95, 80],
}
print("Q8:", student_data)

# Q9: Convert the dictionary into a DataFrame
df = pd.DataFrame(student_data)
print("Q9:\n", df)

# Q10: Display only the Name column
print("Q10:\n", df["Name"])

# Q11: Display the Name and Marks columns
print("Q11:\n", df[["Name", "Marks"]])

# Q12: Access the first student's name
print("Q12:", df["Name"][0])

# Q13: Display all column names
print("Q13:", df.columns)

# Q14: Find the number of rows and columns
print("Q14:", df.shape)

# Q15: Display the data type of each column
print("Q15:\n", df.dtypes)


# SECTION C: CSV FILE AND DATA INSPECTION
# Keep cars.csv in the same folder as this script.

# Q16: Read and display the CSV file
cars = pd.read_csv("cars.csv")
print("Q16:\n", cars)

# Q17: Display the first five rows
print("Q17:\n", cars.head())

# Q18: Display the last five rows
print("Q18:\n", cars.tail())

# Q19: Display the first ten rows
print("Q19:\n", cars.head(10))

# Q20: Display the last three rows
print("Q20:\n", cars.tail(3))

# Q21: Find the total number of records
print("Q21:", len(cars))

# Q22: Display complete information about the dataset
print("Q22:")
cars.info()

# Q23: Display the statistical summary
print("Q23:\n", cars.describe())


# SECTION D: DATA ANALYSIS AND MANIPULATION

# Q24: Find the average value of the symboling column
print("Q24:", cars["symboling"].mean())

# Q25: Display all unique fuel types
print("Q25:", cars["fuel-type"].unique())

# Q26: Count the occurrences of each engine type
print("Q26:\n", cars["engine-type"].value_counts())

# Q27: Find the total number of duplicate rows
print("Q27:", cars.duplicated().sum())

# Q28: Find the number of null values in each column
print("Q28:\n", cars.isnull().sum())

# Q29: Find the indexes of all BMW cars
print("Q29:", cars[cars["make"] == "bmw"].index)

# Q30: Create area and round the width column
cars["area"] = cars["width"] * cars["height"]
cars["width"] = cars["width"].round(0)
print("Q30:\n", cars[["width", "height", "area"]])
