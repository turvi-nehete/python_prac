import pandas as pd
import numpy as np
import matplotlib.pyplot as plt

data={
    "name":["Riya", "Aman", "Neha", "Karan", "Pooja"],
    "marks":[23,24,25,21,22]
}

df=pd.DataFrame(data)

print("student data:")
print(df)

avg_marks=np.mean(df["marks"])
max_marks=np.max(df["marks"])
min_marks=np.min(df["marks"])

print("\nAverage Marks:", avg_marks)
print("Maximum Marks:", max_marks)
print("Minimum Marks:", min_marks)

plt.bar(df["name"],df["marks"])
plt.xlabel("student name")
plt.ylabel("marks")
plt.title("students marks bar chart")
plt.show()
