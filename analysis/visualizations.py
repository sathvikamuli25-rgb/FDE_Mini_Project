
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
from pathlib import Path

# Load cleaned dataset
df = pd.read_csv("data/cleaned_restaurants.csv")

# Create assets folder if it doesn't exist
Path("assets").mkdir(exist_ok=True)

# Set chart style
sns.set_theme(style="whitegrid")

# -----------------------------------
# CHART 1: Restaurants by Category
# -----------------------------------
plt.figure(figsize=(9, 5))

category_counts = df["restaurant_type"].value_counts()

sns.barplot(
    x=category_counts.index,
    y=category_counts.values
)

plt.title("Number of Restaurants by Category")
plt.xlabel("Restaurant Category")
plt.ylabel("Number of Restaurants")

plt.tight_layout()
plt.savefig("assets/restaurants_by_category.png", dpi=300)
plt.close()


# -----------------------------------
# CHART 2: Rating Distribution
# -----------------------------------
plt.figure(figsize=(9, 5))

sns.histplot(
    data=df,
    x="rating",
    bins=10,
    kde=True
)

plt.title("Distribution of Restaurant Ratings")
plt.xlabel("Restaurant Rating")
plt.ylabel("Number of Restaurants")

plt.tight_layout()
plt.savefig("assets/rating_distribution.png", dpi=300)
plt.close()


# -----------------------------------
# CHART 3: Average Cost by Category
# -----------------------------------
plt.figure(figsize=(9, 5))

average_cost = (
    df.groupby("restaurant_type")["approx_cost_for_two"]
    .mean()
    .sort_values(ascending=False)
)

sns.barplot(
    x=average_cost.index,
    y=average_cost.values
)

plt.title("Average Cost for Two People by Category")
plt.xlabel("Restaurant Category")
plt.ylabel("Average Cost (₹)")

plt.tight_layout()
plt.savefig("assets/average_cost_by_category.png", dpi=300)
plt.close()


# -----------------------------------
# CHART 4: Online Ordering Availability
# -----------------------------------
plt.figure(figsize=(7, 7))

online_counts = df["online_order"].value_counts()

plt.pie(
    online_counts.values,
    labels=online_counts.index,
    autopct="%1.1f%%",
    startangle=90
)

plt.title("Online Ordering Availability")
plt.tight_layout()
plt.savefig("assets/online_ordering.png", dpi=300)
plt.close()


# -----------------------------------
# CHART 5: Votes vs Restaurant Rating
# -----------------------------------
plt.figure(figsize=(9, 5))

sns.scatterplot(
    data=df,
    x="votes",
    y="rating",
    hue="restaurant_type",
    alpha=0.7
)

plt.title("Restaurant Ratings vs Number of Votes")
plt.xlabel("Number of Votes")
plt.ylabel("Restaurant Rating")

plt.tight_layout()
plt.savefig("assets/votes_vs_rating.png", dpi=300)
plt.close()


print("All 5 visualizations created successfully!")

print("\nGenerated chart files:")
for file in Path("assets").glob("*.png"):
    print(file)
