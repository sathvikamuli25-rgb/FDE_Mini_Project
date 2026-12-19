
import sqlite3
import pandas as pd
from pathlib import Path

# Database and dataset paths
DB_PATH = "database/restaurant.db"
CSV_PATH = "data/cleaned_restaurants.csv"

# Create database folder if needed
Path("database").mkdir(exist_ok=True)

# Load cleaned dataset
df = pd.read_csv(CSV_PATH)

# Connect to SQLite database
connection = sqlite3.connect(DB_PATH)

# Store data in SQLite table
df.to_sql(
    "restaurants",
    connection,
    if_exists="replace",
    index=False
)

print("Database created successfully!")

# Verify inserted records
cursor = connection.cursor()

cursor.execute("SELECT COUNT(*) FROM restaurants")
total = cursor.fetchone()[0]

print("Total records inserted:", total)

# Display first 5 records
cursor.execute("SELECT * FROM restaurants LIMIT 5")

rows = cursor.fetchall()

for row in rows:
    print(row)

connection.close()

print("\nDatabase connection closed.")
