# Case Study 1: Tips Dataset
# (Total: 25 Marks)
# 1. NumPy arrays – 2 marks
# 2. Detect missing values – 5 marks
# 3. Fill missing values using median – 5 marks
# 4. Rank customers by tip percentage – 5 marks
# 5. Scatter plot – 8 marks

import numpy as np
import pandas as pd 
import matplotlib.pyplot as plt
df=pd.read_csv("File name")
print(df.head())

Total_bill = df['total_bill'].to_numpy()
tip=df['tip'].to_numpy()
print(total_bill)
print(tip)

print("Missing values")
print(df[['total_bill','tip']].isnull().sum())
print("Missing values in tip:")
print(df['tip'].isnull().sum())

median_value = df['tip'].median()
df['tip'] = df['tip'].fillna(median_value)
print(df['tip'])

df['tip_percentage'] = (df['tip'] / df['total_bill']) * 100
df = df.sort_values('tip_percentage', ascending=False)
print(df[['total_bill', 'tip', 'tip_percentage']])

plt.scatter(df['total_bill'], df['tip'])
plt.xlabel("Total Bill")
plt.ylabel("Tip")
plt.title("Total Bill vs Tip")
plt.show()