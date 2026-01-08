import pandas as pd
import numpy as np
import matplotlib.pyplot as plt

data={
    "month":["Jan", "Feb", "Mar", "Apr", "May", "Jun"],
    "Sales": [12000, 15000, 10000, 18000, 20000, 17000]
}
df=pd.DataFrame(data)
print("monthly sales ")
print(df)

total=np.sum(df["Sales"])
avg=np.mean(df["Sales"])

print("total sales:", total)
print("avg sales", avg)

plt.plot(df["month"],df["Sales"])
plt.xlabel("month")
plt.ylabel("sales")
plt.title("monthly sales report ")
plt.show()