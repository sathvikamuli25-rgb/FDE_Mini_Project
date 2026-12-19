
import sqlite3
import pandas as pd

# Connect to database
connection = sqlite3.connect("database/restaurant.db")

# Define SQL queries
queries = {
    "Total Restaurants": """
        SELECT COUNT(*) AS total_restaurants
        FROM restaurants
    """,

    "Average Rating": """
        SELECT ROUND(AVG(rating), 2) AS average_rating
        FROM restaurants
    """,

    "Top Rated Restaurants": """
        SELECT restaurant_name, rating, votes
        FROM restaurants
        ORDER BY rating DESC, votes DESC
        LIMIT 10
    """,

    "Restaurants by Category": """
        SELECT restaurant_type,
               COUNT(*) AS total_restaurants
        FROM restaurants
        GROUP BY restaurant_type
        ORDER BY total_restaurants DESC
    """,

    "Average Cost by Category": """
        SELECT restaurant_type,
               ROUND(AVG(approx_cost_for_two), 2) AS average_cost
        FROM restaurants
        GROUP BY restaurant_type
        ORDER BY average_cost DESC
    """,

    "Online Ordering": """
        SELECT online_order, COUNT(*) AS total_restaurants
        FROM restaurants
        GROUP BY online_order
    """,

    "Most Voted Restaurants": """
        SELECT restaurant_name, votes, rating
        FROM restaurants
        ORDER BY votes DESC
        LIMIT 10
    """
}

# Execute and display each query
for title, query in queries.items():

    print("\n" + "=" * 55)
    print(title)
    print("=" * 55)

    result = pd.read_sql_query(query, connection)

    print(result.to_string(index=False))

connection.close()

print("\nAll SQL queries executed successfully!")
