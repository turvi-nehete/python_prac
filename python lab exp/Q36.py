# Create a program that: 
# 1. Loads monthly sales data into a Pandas DataFrame (e.g., 6 months). 
# 2. Calculates the total and average sales using NumPy. 
# 3. Plots a line graph of month vs. sales using Matplotlib. 
# Use pandas, numpy, and matplotlib.pyplot.plot().

import pandas as pd
import numpy as np
import matplotlib.pyplot as plt

data = {
    "Month": ["Jan", "Feb", "Mar", "Apr", "May", "Jun"],
    "Sales": [12000, 15000, 10000, 18000, 20000, 17000]
}

df = pd.DataFrame(data)

print("Monthly Sales Data:")
print(df)

total_sales = np.sum(df["Sales"])
average_sales = np.mean(df["Sales"])

print("\nTotal Sales:", total_sales)
print("Average Sales:", average_sales)

plt.plot(df["Month"], df["Sales"])
plt.xlabel("Month")
plt.ylabel("Sales")
plt.title("Monthly Sales Report")
plt.show()
