import pandas as pd

# Read CSV dataset
df = pd.read_csv("employees.csv")

print("Original Dataset")
print(df)

print("\nDataset Information")
print(df.info())

print("\nMissing Values")
print(df.isnull().sum())

# Fill missing numerical values with mean
df["Age"] = df["Age"].fillna(df["Age"].mean())
df["Salary"] = df["Salary"].fillna(df["Salary"].mean())

# Fill missing city names
df["City"] = df["City"].fillna("Unknown")

# Remove duplicate rows
df = df.drop_duplicates()

# Remove leading/trailing spaces
df["City"] = df["City"].str.strip()

# Convert city names to title case
df["City"] = df["City"].str.title()

print("\nCleaned Dataset")
print(df)

# Save cleaned dataset
df.to_csv("cleaned_employees.csv", index=False)

print("\nCleaned dataset saved successfully.")