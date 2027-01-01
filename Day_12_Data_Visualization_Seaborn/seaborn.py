# SEABORN PRACTICAL ASSIGNMENT - 02
# Student name: ____________________
# Date: 1-1-2027
# Dataset: train.csv (Titanic data adapted for this assignment)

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

# Set a simple Seaborn style for all plots.
sns.set_style("whitegrid")


# ==================== PART A - DATA LOADING AND INSPECTION ====================

# Q1. Import NumPy, Pandas, Matplotlib and Seaborn.
# The required libraries are imported above.

# Q2. Load the given CSV file into a Pandas DataFrame.
df = pd.read_csv(r"C:\Users\lenovo\Downloads\train.csv")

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
numerical_columns = ["PassengerId", "Survived", "Pclass", "Age", "SibSp",
                     "Parch", "Fare"]
for column in numerical_columns:
    df[column] = df[column].replace("?", np.nan)

# Q9. Convert numerical columns into numeric data types.
for column in numerical_columns:
    df[column] = pd.to_numeric(df[column], errors="coerce")

# The assignment questions for Maths, Science and English are adapted to
# Age, Fare and SibSp because these are the available numerical columns.

# Q10. Fill missing values in numerical columns using their mean.
for column in numerical_columns:
    df[column] = df[column].fillna(df[column].mean())

# Q11. Handle missing student names appropriately.
# In this dataset, student-name values are taken from the Name column.
df["Name"] = df["Name"].fillna("Unknown")

# Missing values in other text columns are also replaced with "Unknown".
text_columns = df.select_dtypes(include=["object"]).columns
for column in text_columns:
    df[column] = df[column].fillna("Unknown")

# Q12. Standardize Department names.
# Pclass is used as Department; extra spaces are removed and text is standardized.
df["Department"] = df["Pclass"].astype(str).str.strip().str.title()

# Q13. Check again and confirm that no missing values remain.
print("\nQ13. Missing values after cleaning:")
print(df.isnull().sum())
print("\nTotal remaining missing values:", df.isnull().sum().sum())


# ==================== PART C - SEABORN VISUALIZATION ====================

# Q14. Scatter Plot (Maths vs Science).
# Maths = Age and Science = Fare for the supplied Titanic dataset.
plt.figure(figsize=(8, 5))
sns.scatterplot(data=df, x="Age", y="Fare")
plt.title("Scatter Plot: Age (Maths) vs Fare (Science)")
plt.xlabel("Age / Maths")
plt.ylabel("Fare / Science")
plt.tight_layout()
plt.show()

# Q15. Box Plot for Maths, Science and English marks.
marks = df[["Age", "Fare", "SibSp"]]
plt.figure(figsize=(8, 5))
sns.boxplot(data=marks)
plt.title("Box Plot: Age, Fare and SibSp")
plt.xlabel("Adapted Subject / Column")
plt.ylabel("Value")
plt.tight_layout()
plt.show()

# Q16. Line Plot for Maths marks.
plt.figure(figsize=(10, 5))
sns.lineplot(data=df, x=df.index, y="Age")
plt.title("Line Plot: Age (Maths)")
plt.xlabel("Row Index")
plt.ylabel("Age / Maths")
plt.tight_layout()
plt.show()

# Q17. Bar Plot for Maths marks.
first_30 = df.head(30)
plt.figure(figsize=(12, 5))
sns.barplot(data=first_30, x=first_30.index, y="Age")
plt.title("Bar Plot: First 30 Age Values (Maths)")
plt.xlabel("Row Index")
plt.ylabel("Age / Maths")
plt.tight_layout()
plt.show()

# Q18. Histogram for Maths marks using 7 bins.
plt.figure(figsize=(8, 5))
sns.histplot(data=df, x="Age", bins=7)
plt.title("Histogram: Age (Maths) using 7 Bins")
plt.xlabel("Age / Maths")
plt.ylabel("Count")
plt.tight_layout()
plt.show()

# Q19. KDE Plot with a filled area.
plt.figure(figsize=(8, 5))
sns.kdeplot(data=df, x="Age", fill=True)
plt.title("KDE Plot: Age (Maths)")
plt.xlabel("Age / Maths")
plt.ylabel("Density")
plt.tight_layout()
plt.show()

# Q20. Count Plot for Department.
plt.figure(figsize=(8, 5))
sns.countplot(data=df, x="Department")
plt.title("Count Plot: Department (Pclass)")
plt.xlabel("Department / Pclass")
plt.ylabel("Count")
plt.tight_layout()
plt.show()

# Q21. Display only the numeric columns.
print("\nQ21. Numeric columns:")
numeric_df = df.select_dtypes(include=["number"])
print(numeric_df)

# Q22. Heatmap using correlation of numerical columns.
plt.figure(figsize=(10, 7))
sns.heatmap(numeric_df.corr(), annot=True, cmap="coolwarm", fmt=".2f")
plt.title("Heatmap: Correlation of Numerical Columns")
plt.tight_layout()
plt.show()

# Q23. Count students in each Department using value_counts().
print("\nQ23. Department counts:")
print(df["Department"].value_counts())

# Q24. Violin Plot for Maths marks by Department.
plt.figure(figsize=(8, 5))
sns.violinplot(data=df, x="Department", y="Age")
plt.title("Violin Plot: Age (Maths) by Department (Pclass)")
plt.xlabel("Department / Pclass")
plt.ylabel("Age / Maths")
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