# Write a program that: 
# 1. Creates a Pandas DataFrame with names and marks of 5 students. 
# 2. Uses NumPy to calculate the average, maximum, and minimum marks. 
# 3. Uses Matplotlib to display a bar chart of student names vs. marks. 
# Use pandas.DataFrame, numpy.mean(), and matplotlib.pyplot.bar().

import pandas as pd
import numpy as np
import matplotlib.pyplot as plt

data = {
    "Name": ["Riya", "Aman", "Neha", "Karan", "Pooja"],
    "Marks": [85, 78, 92, 70, 88]
}

df = pd.DataFrame(data)

print("Student Data:")
print(df)

average_marks = np.mean(df["Marks"])
maximum_marks = np.max(df["Marks"])
minimum_marks = np.min(df["Marks"])

print("\nAverage Marks:", average_marks)
print("Maximum Marks:", maximum_marks)
print("Minimum Marks:", minimum_marks)

plt.bar(df["Name"], df["Marks"])
plt.xlabel("Student Name")
plt.ylabel("Marks")
plt.title("Student Marks Bar Chart")
plt.show()
