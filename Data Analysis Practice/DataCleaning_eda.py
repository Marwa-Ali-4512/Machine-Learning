
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns

# 1. Create Dataset
data = {
    "Name": ["Ali", "Sara", "Ahmed", "John", "Ayesha", "Sara", "Usman"],
    "Age": [20, 22, np.nan, 25, 21, 22, 24],
    "Marks": [85, 90, 78, np.nan, 95, 90, 88],
    "City": ["Peshawar", "Lahore", "Peshawar", "Karachi", None, "Lahore", "Islamabad"]
}

df = pd.DataFrame(data)

print("Original Dataset:")
print(df)

# 2. Dataset Information
print("\nDataset Information:")
print(df.info())

# 3. Check Missing Values
print("\nMissing Values:")
print(df.isnull().sum())

# 4. Handle Missing Values
df["Age"] = df["Age"].fillna(df["Age"].mean())
df["Marks"] = df["Marks"].fillna(df["Marks"].mean())
df["City"] = df["City"].fillna("Unknown")

print("\nAfter Handling Missing Values:")
print(df)

# 5. Remove Duplicate Rows
df = df.drop_duplicates()

print("\nAfter Removing Duplicates:")
print(df)

# 6. Statistical Summary
print("\nStatistical Summary:")
print(df.describe())

# 7. Unique Values
print("\nUnique Cities:")
print(df["City"].unique())

# 8. Group By Analysis
print("\nAverage Marks by City:")
print(df.groupby("City")["Marks"].mean())

# 9. Visualization - Age Distribution
plt.figure(figsize=(7, 4))
sns.histplot(df["Age"], kde=True)
plt.title("Age Distribution")
plt.show()

# 10. Visualization - Marks Distribution
plt.figure(figsize=(7, 4))
sns.histplot(df["Marks"], kde=True)
plt.title("Marks Distribution")
plt.show()

# 11. Visualization - Marks by City
plt.figure(figsize=(8, 4))
sns.barplot(data=df, x="City", y="Marks")
plt.title("Average Marks by City")
plt.show()

# 12. Correlation Heatmap
plt.figure(figsize=(6, 4))
sns.heatmap(df[["Age", "Marks"]].corr(), annot=True, cmap="coolwarm")
plt.title("Correlation Heatmap")
plt.show()

print("\nData Cleaning and EDA Completed Successfully!")
