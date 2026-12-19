
import pandas as pd

# Load the restaurant dataset
df = pd.read_csv("data/raw_restaurants.csv")

# Display dataset dimensions
print("\n========== DATASET SHAPE ==========")
print(df.shape)

# Display all column names
print("\n========== COLUMN NAMES ==========")
print(df.columns.tolist())

# Display dataset information
print("\n========== DATASET INFORMATION ==========")
df.info()

# Check missing values
print("\n========== MISSING VALUES ==========")
print(df.isnull().sum())

# Check duplicate records
print("\n========== DUPLICATE RECORDS ==========")
print(df.duplicated().sum())

# Display statistical summary
print("\n========== STATISTICAL SUMMARY ==========")
print(df.describe(include="all"))


# Examine unique categorical values
print("\n========== UNIQUE VALUES ==========")

for column in ["online_order", "book_table", "rate", "listed_in(type)"]:
    print(f"\n{column}:")
    print(df[column].unique())

# Check rating frequencies
print("\n========== RATING FREQUENCIES ==========")
print(df["rate"].value_counts())

# Check numerical ranges
print("\n========== NUMERICAL RANGES ==========")
print("Votes:")
print(df["votes"].describe())

print("\nApproximate cost:")
print(df["approx_cost(for two people)"].describe())

# Display repeated restaurant names
print("\n========== REPEATED RESTAURANT NAMES ==========")
print(df[df["name"].duplicated(keep=False)].sort_values("name"))
