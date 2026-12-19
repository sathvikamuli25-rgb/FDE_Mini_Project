
import pandas as pd
import numpy as np
from pathlib import Path

# ==========================================
# 1. LOAD RAW DATASET
# ==========================================

df = pd.read_csv("data/raw_restaurants.csv")

print("Original dataset shape:", df.shape)

# ==========================================
# 2. CLEAN COLUMN NAMES
# ==========================================

df.columns = [
    "restaurant_name",
    "online_order",
    "book_table",
    "rating",
    "votes",
    "approx_cost_for_two",
    "restaurant_type"
]

# ==========================================
# 3. REMOVE EXTRA SPACES
# ==========================================

for column in df.select_dtypes(include=["object", "str"]).columns:
    df[column] = df[column].str.strip()

# ==========================================
# 4. HANDLE MISSING VALUES
# ==========================================

print("\nMissing values before cleaning:")
print(df.isnull().sum())

# Remove records without a restaurant name
df = df.dropna(subset=["restaurant_name"])

# Keep unknown ratings as missing rather than
# inventing customer ratings.
df["rating"] = df["rating"].replace("", np.nan)

# ==========================================
# 5. REMOVE EXACT DUPLICATE RECORDS
# ==========================================

duplicates = df.duplicated().sum()

print("\nDuplicate records found:", duplicates)

df = df.drop_duplicates()

# ==========================================
# 6. CLEAN AND CONVERT RATINGS
# ==========================================

# Extract numerical rating from values like 3.8/5
df["rating"] = (
    df["rating"]
    .astype("string")
    .str.extract(r"(\d+(?:\.\d+)?)")[0]
)

df["rating"] = pd.to_numeric(
    df["rating"], errors="coerce"
)

# ==========================================
# 7. CONVERT NUMERICAL COLUMNS
# ==========================================

df["votes"] = pd.to_numeric(
    df["votes"], errors="coerce"
)

df["approx_cost_for_two"] = pd.to_numeric(
    df["approx_cost_for_two"], errors="coerce"
)

# ==========================================
# 8. HANDLE INCONSISTENT YES/NO VALUES
# ==========================================

for column in ["online_order", "book_table"]:
    df[column] = (
        df[column]
        .astype("string")
        .str.strip()
        .str.title()
    )

    df[column] = df[column].replace({
        "Y": "Yes",
        "N": "No"
    })

# ==========================================
# 9. ENCODE CATEGORICAL DATA
# ==========================================

# Yes = 1, No = 0
df["online_order_encoded"] = df[
    "online_order"
].map({"Yes": 1, "No": 0})

df["book_table_encoded"] = df[
    "book_table"
].map({"Yes": 1, "No": 0})

# Category encoding
df["restaurant_type_encoded"] = (
    df["restaurant_type"].astype("category").cat.codes
)

print("\nRestaurant type encoding:")
print(
    df[["restaurant_type", "restaurant_type_encoded"]]
    .drop_duplicates()
    .sort_values("restaurant_type_encoded")
)

# ==========================================
# 10. OUTLIER DETECTION USING IQR
# ==========================================

print("\n========== OUTLIER DETECTION ==========")

for column in ["votes", "approx_cost_for_two", "rating"]:

    Q1 = df[column].quantile(0.25)
    Q3 = df[column].quantile(0.75)

    IQR = Q3 - Q1

    lower_limit = Q1 - 1.5 * IQR
    upper_limit = Q3 + 1.5 * IQR

    outliers = df[
        (df[column] < lower_limit) |
        (df[column] > upper_limit)
    ]

    print(f"\n{column}")
    print("Lower limit:", lower_limit)
    print("Upper limit:", upper_limit)
    print("Outliers found:", len(outliers))

# We retain potential outliers because they
# may represent genuine restaurant data.

# ==========================================
# 11. FINAL DATASET CHECK
# ==========================================

print("\n========== FINAL DATASET ==========")

print("Final shape:", df.shape)

print("\nMissing values:")
print(df.isnull().sum())

print("\nData types:")
print(df.dtypes)

# ==========================================
# 12. SAVE CLEANED DATASET
# ==========================================

Path("data").mkdir(exist_ok=True)

df.to_csv(
    "data/cleaned_restaurants.csv",
    index=False
)

print("\nCleaned dataset saved successfully!")
