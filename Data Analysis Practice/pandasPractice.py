
import pandas as pd

# 1. Create Dataset
data = {
    "Name": ["Ali", "Sara", "Ahmed", "Ayesha", "Usman", "Fatima"],
    "Age": [22, 25, 30, 21, 28, 24],
    "Marks": [80, 90, 75, 95, 60, 85],
    "City": ["Peshawar", "Islamabad", "Lahore", "Peshawar", "Karachi", "Lahore"]
}

df = pd.DataFrame(data)

# 2. Display Dataset
print("Complete Dataset:")
print(df)

# 3. Select Columns
print("\nStudent Names:")
print(df["Name"])

print("\nNames and Marks:")
print(df[["Name", "Marks"]])

# 4. Select Rows
print("\nFirst Two Students:")
print(df.iloc[0:2])

# 5. Filter Data
print("\nStudents with Marks Above 80:")
print(df[df["Marks"] > 80])

print("\nStudents Above Age 25:")
print(df[df["Age"] > 25])

# 6. Sort Data
print("\nSorted by Marks (Ascending):")
print(df.sort_values(by="Marks"))

print("\nSorted by Marks (Descending):")
print(df.sort_values(by="Marks", ascending=False))

# 7. Statistical Calculations
print("\nAverage Marks:", df["Marks"].mean())
print("Highest Marks:", df["Marks"].max())
print("Lowest Marks:", df["Marks"].min())
print("Total Marks:", df["Marks"].sum())

# 8. Check Missing Values
print("\nMissing Values:")
print(df.isnull().sum())

# 9. Create Dataset with Missing Values
df.loc[2, "Age"] = None
print("\nDataset with Missing Values:")
print(df)

# 10. Fill Missing Values
df["Age"] = df["Age"].fillna(df["Age"].mean())
print("\nAfter Filling Missing Values:")
print(df)

# 11. Remove Duplicates
df = pd.concat([df, df.iloc[[0]]], ignore_index=True)

print("\nBefore Removing Duplicates:")
print(df)

df = df.drop_duplicates()

print("\nAfter Removing Duplicates:")
print(df)

# 12. Save Dataset
df.to_csv("students.csv", index=False)

print("\nDataset Saved Successfully~")
