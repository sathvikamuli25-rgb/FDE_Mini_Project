
import streamlit as st
import pandas as pd
import sqlite3
import plotly.express as px
from pathlib import Path

# --------------------------------
# PAGE CONFIGURATION
# --------------------------------
st.set_page_config(
    page_title="Restaurant Business Analysis",
    page_icon="🍽️",
    layout="wide"
)

# --------------------------------
# LOAD DATABASE
# --------------------------------
DB_PATH = "database/restaurant.db"

@st.cache_data
def load_data():
    connection = sqlite3.connect(DB_PATH)
    df = pd.read_sql_query("SELECT * FROM restaurants", connection)
    connection.close()
    return df

df = load_data()

# --------------------------------
# SIDEBAR
# --------------------------------
st.sidebar.title("🍽️ Restaurant Analytics")
st.sidebar.write("Explore restaurant business insights.")

page = st.sidebar.radio(
    "Navigate",
    ["Dashboard", "Restaurant Data", "SQL Analysis", "About Project"]
)

# --------------------------------
# DASHBOARD
# --------------------------------
if page == "Dashboard":

    st.title("🍽️ Restaurant Business Analysis")
    st.write(
        "An interactive dashboard to explore restaurant ratings, "
        "pricing, popularity and online ordering."
    )

    st.divider()

    # KPI METRICS
    col1, col2, col3, col4 = st.columns(4)

    col1.metric("Total Restaurants", len(df))
    col2.metric("Average Rating", f"{df['rating'].mean():.2f}/5")
    col3.metric("Average Cost for Two", f"₹{df['approx_cost_for_two'].mean():.0f}")
    col4.metric("Total Votes", f"{df['votes'].sum():,}")

    st.divider()

    # CATEGORY FILTER
    categories = st.multiselect(
        "Select Restaurant Categories",
        options=sorted(df["restaurant_type"].dropna().unique()),
        default=sorted(df["restaurant_type"].dropna().unique())
    )

    filtered_df = df[df["restaurant_type"].isin(categories)]

    if filtered_df.empty:
        st.warning("Please select at least one category.")
    else:
        # CHART 1
        st.subheader("Restaurants by Category")

        category_data = (
            filtered_df["restaurant_type"]
            .value_counts()
            .reset_index()
        )
        category_data.columns = ["Category", "Restaurants"]

        fig1 = px.bar(
            category_data,
            x="Category",
            y="Restaurants",
            color="Category",
            title="Number of Restaurants in Each Category"
        )
        st.plotly_chart(fig1, use_container_width=True)

        # CHART 2
        st.subheader("Restaurant Rating Distribution")

        fig2 = px.histogram(
            filtered_df,
            x="rating",
            nbins=10,
            title="Distribution of Restaurant Ratings"
        )
        st.plotly_chart(fig2, use_container_width=True)

        # CHART 3
        st.subheader("Average Cost by Category")

        cost_data = (
            filtered_df.groupby("restaurant_type")["approx_cost_for_two"]
            .mean()
            .reset_index()
        )

        fig3 = px.bar(
            cost_data,
            x="restaurant_type",
            y="approx_cost_for_two",
            color="restaurant_type",
            title="Average Cost for Two People",
            labels={
                "restaurant_type": "Category",
                "approx_cost_for_two": "Average Cost (₹)"
            }
        )
        st.plotly_chart(fig3, use_container_width=True)

        # CHART 4
        st.subheader("Online Ordering Availability")

        online_data = filtered_df["online_order"].value_counts().reset_index()
        online_data.columns = ["Online Ordering", "Restaurants"]

        fig4 = px.pie(
            online_data,
            names="Online Ordering",
            values="Restaurants",
            title="Online Ordering Availability",
            hole=0.4
        )
        st.plotly_chart(fig4, use_container_width=True)

        # CHART 5
        st.subheader("Votes vs Restaurant Ratings")

        fig5 = px.scatter(
            filtered_df,
            x="votes",
            y="rating",
            color="restaurant_type",
            hover_name="restaurant_name",
            title="Restaurant Popularity vs Rating"
        )
        st.plotly_chart(fig5, use_container_width=True)

        st.success("Dashboard loaded successfully!")

# --------------------------------
# RESTAURANT DATA
# --------------------------------
elif page == "Restaurant Data":

    st.title("Restaurant Dataset")

    search = st.text_input("Search restaurant by name")

    display_df = df.copy()

    if search:
        display_df = display_df[
            display_df["restaurant_name"].str.contains(
                search, case=False, na=False
            )
        ]

    st.dataframe(display_df, use_container_width=True)

    st.write(f"Showing {len(display_df)} records.")

# --------------------------------
# SQL ANALYSIS
# --------------------------------
elif page == "SQL Analysis":

    st.title("SQL Business Analysis")

    connection = sqlite3.connect(DB_PATH)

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
            SELECT restaurant_type, COUNT(*) AS total_restaurants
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

    for title, query in queries.items():
        st.subheader(title)
        result = pd.read_sql_query(query, connection)
        st.dataframe(result, use_container_width=True)

    connection.close()

# --------------------------------
# ABOUT PROJECT
# --------------------------------
elif page == "About Project":

    st.title("About the Project")

    st.write("""
    ### Restaurant Business Analysis

    This project analyses restaurant business data to identify
    useful insights about restaurant ratings, popularity,
    pricing and online ordering.

    **Technologies Used:**

    - Python
    - Pandas and NumPy
    - Matplotlib and Seaborn
    - Plotly
    - SQLite
    - Streamlit

    **Project Workflow:**

    1. Dataset collection
    2. Data inspection and preprocessing
    3. Data cleaning and encoding
    4. Database creation using SQLite
    5. SQL-based business analysis
    6. Data visualization
    7. Interactive dashboard development
    """)
