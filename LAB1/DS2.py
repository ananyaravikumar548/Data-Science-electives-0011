import pandas as pd

# Read dataset
df = pd.read_csv("employees1.csv")

print("Original Dataset")
print(df)

# ------------------------------
# Filtering
# ------------------------------
print("\nEmployees with Salary > 45000")
filtered = df[df["Salary"] > 45000]
print(filtered)

# ------------------------------
# Sorting
# ------------------------------
print("\nSorted by Salary (Descending)")
sorted_df = df.sort_values(by="Salary", ascending=False)
print(sorted_df)

# ------------------------------
# Grouping
# ------------------------------
print("\nGrouped by Department")
grouped = df.groupby("Department")

# ------------------------------
# Aggregation
# ------------------------------
print("\nAverage Salary by Department")
print(grouped["Salary"].mean())

print("\nMaximum Salary by Department")
print(grouped["Salary"].max())

print("\nEmployee Count by Department")
print(grouped["Salary"].count())

# ------------------------------
# Pivot Table
# ------------------------------
print("\nPivot Table")
pivot = pd.pivot_table(
    df,
    values="Salary",
    index="Department",
    columns="City",
    aggfunc="mean"
)
print(pivot)

# ------------------------------
# Melt
# ------------------------------
print("\nMelted Dataset")
melted = pd.melt(
    df,
    id_vars=["ID", "Name"],
    value_vars=["Department", "City"]
)
print(melted)