# SEABORN PRACTICAL ASSIGNMENT - 02
# Student name: ____________________
# Date: 1-1-2027
# Dataset: student_marks.csv

import numpy as np
import pandas as pd
import matplotlib.pyplot as plt

# Prevent this file's name from shadowing the installed Seaborn package.
import os
import sys

script_directory = os.path.dirname(os.path.abspath(__file__))
sys.path = [
    path for path in sys.path
    if path not in ("", ".", script_directory)
]

import seaborn as sns

# Set a clean Seaborn style for all plots.
sns.set_style("whitegrid")


# ==================== PART A - DATA LOADING AND INSPECTION ====================

# Q1. Import NumPy, Pandas, Matplotlib and Seaborn.
# The required libraries are imported above.

# Q2. Load the given CSV file into a Pandas DataFrame.
csv_path = os.path.join(script_directory, "student_marks.csv")
df = pd.read_csv(csv_path)

# Q3. Display the first 5 rows of the dataset.
print("Q3. First 5 rows:")
print(df.head())

# Q4. Display the number of rows and columns, column names, and data types.
print("\nQ4. Number of rows and columns:")
print(df.shape)

print("\nQ4. Column names:")
print(df.columns)

print("\nQ4. Data types:")
print(df.dtypes)


# ==================== PART B - DATA CLEANING ====================

# Q5. Check duplicate rows and display the duplicate records.
duplicate_rows = df[df.duplicated()]
print("\nQ5. Duplicate rows:")
print(duplicate_rows)

# Q6. Remove all duplicate rows from the dataset.
df = df.drop_duplicates()

# Q7. Check and display null/missing values in each column.
print("\nQ7. Missing values before cleaning:")
print(df.isnull().sum())

# Q8. Replace '?' marks in numerical columns with null values.
numerical_columns = ["Maths", "Science", "English"]
for column in numerical_columns:
    df[column] = df[column].replace("?", np.nan)

# Q9. Convert numerical columns into numeric data types.
for column in numerical_columns:
    df[column] = pd.to_numeric(df[column], errors="coerce")

# Q10. Fill missing values in numerical columns using their mean.
for column in numerical_columns:
    df[column] = df[column].fillna(df[column].mean())

# Q11. Handle missing student names appropriately.
df["Student Name"] = df["Student Name"].fillna("Unknown")

# Q12. Standardize Department names.
# Fill missing Department values, strip extra spaces, and apply title case.
df["Department"] = (
    df["Department"]
    .fillna("Unknown")
    .astype(str)
    .str.strip()
    .str.title()
)

# Q13. Check again and confirm that no missing values remain.
print("\nQ13. Missing values after cleaning:")
print(df.isnull().sum())
print("\nTotal remaining missing values:", df.isnull().sum().sum())


# ==================== PART C - SEABORN VISUALIZATION ====================

# Q14. Scatter Plot (Maths vs Science).
plt.figure(figsize=(8, 5))
sns.scatterplot(data=df, x="Maths", y="Science", hue="Department")
plt.title("Scatter Plot: Maths vs Science")
plt.xlabel("Maths Marks")
plt.ylabel("Science Marks")
plt.tight_layout()
plt.show()

# Q15. Box Plot for Maths, Science and English marks.
marks = df[["Maths", "Science", "English"]]
plt.figure(figsize=(8, 5))
sns.boxplot(data=marks)
plt.title("Box Plot: Maths, Science and English Marks")
plt.xlabel("Subject")
plt.ylabel("Marks")
plt.tight_layout()
plt.show()

# Q16. Line Plot for Maths marks.
plt.figure(figsize=(10, 5))
sns.lineplot(data=df, x=df.index, y="Maths")
plt.title("Line Plot: Maths Marks")
plt.xlabel("Student Index")
plt.ylabel("Maths Marks")
plt.tight_layout()
plt.show()

# Q17. Bar Plot for Maths marks.
plt.figure(figsize=(14, 6))
sns.barplot(data=df, x="Student Name", y="Maths")
plt.title("Bar Plot: Maths Marks by Student")
plt.xlabel("Student Name")
plt.ylabel("Maths Marks")
plt.xticks(rotation=75, ha="right")
plt.tight_layout()
plt.show()

# Q18. Histogram for Maths marks using 7 bins.
plt.figure(figsize=(8, 5))
sns.histplot(data=df, x="Maths", bins=7)
plt.title("Histogram: Maths Marks (7 Bins)")
plt.xlabel("Maths Marks")
plt.ylabel("Count")
plt.tight_layout()
plt.show()

# Q19. KDE Plot with a filled area.
plt.figure(figsize=(8, 5))
sns.kdeplot(data=df, x="Maths", fill=True)
plt.title("KDE Plot: Maths Marks")
plt.xlabel("Maths Marks")
plt.ylabel("Density")
plt.tight_layout()
plt.show()

# Q20. Count Plot for Department.
plt.figure(figsize=(8, 5))
sns.countplot(data=df, x="Department")
plt.title("Count Plot: Students per Department")
plt.xlabel("Department")
plt.ylabel("Count")
plt.tight_layout()
plt.show()

# Q21. Display only the numeric columns.
print("\nQ21. Numeric columns:")
numeric_df = df.select_dtypes(include=["number"])
print(numeric_df.head())

# Q22. Heatmap using correlation of numerical columns.
plt.figure(figsize=(8, 6))
sns.heatmap(numeric_df.corr(), annot=True, cmap="coolwarm", fmt=".2f")
plt.title("Heatmap: Correlation of Marks")
plt.tight_layout()
plt.show()

# Q23. Count students in each Department using value_counts().
print("\nQ23. Department counts:")
print(df["Department"].value_counts())

# Q24. Violin Plot for Maths marks by Department.
plt.figure(figsize=(8, 5))
sns.violinplot(data=df, x="Department", y="Maths")
plt.title("Violin Plot: Maths Marks by Department")
plt.xlabel("Department")
plt.ylabel("Maths Marks")
plt.tight_layout()
plt.show()


# ==================== PART D - UNDERSTANDING THE PLOTS ====================

# Q25. Write the one-line purpose of the following plots:

# Scatter Plot: Shows the relationship or pattern between two numerical variables.
# Box Plot: Displays the median, quartiles, and possible outliers of numerical data.
# Line Plot: Shows how a numerical value changes across an order or index.
# Bar Plot: Compares numerical values across categories or positions.
# Histogram: Shows the frequency distribution of a numerical variable.
# KDE Plot: Shows the smooth estimated distribution of a numerical variable.
# Count Plot: Shows the number of observations in each category.
# Heatmap: Shows patterns or strengths of relationships using color.
# Violin Plot: Shows both the distribution and density of values for each category.
