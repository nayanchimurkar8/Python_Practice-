# Case Study 2 – Car Crashes Dataset
import numpy as np
import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt

df = sns.load_dataset('car_crashes')
print(df.head())

# Q1. Create a NumPy array of total crashes
total_crashes=np.array(df["total"])
print("Total Crashes:",total_crashes)

# Q2. Create a Pandas Series for alcohol-related crashes
alcohol_crashes=pd.Series(df["alcohol"])
print("Alcohal Crashes:",alcohol_crashes)

# Q3. Check missing values and fill not_distracted using column mean
print(df.isnull().sum())
mean_value=df["not_distracted"].mean() #Find mean
print("Mean:",mean_value)

# Q4. Select all rows where speeding rate is greater than median
median_value=df["speeding"].median()
print("Median:",median_value)
result=df[df["speeding"]>median_value]
print(result)

# Q5. Scatter plot of alcohol vs speeding
plt.scatter(df["alcohol"],df["speeding"])
plt.xlabel("alcohol")
plt.ylabel("speeding")
plt.title("Scatter graph of speeding vs alcohol")
plt.show()