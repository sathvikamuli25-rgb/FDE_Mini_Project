# 🍽️ Restaurant Business Analysis Dashboard

## 📌 Project Overview

The **Restaurant Business Analysis Dashboard** is a data analysis project developed as part of the Foundation of Data Engineering (FDE) mini project.

The project analyzes restaurant data to understand customer ratings, restaurant categories, online ordering availability, voting patterns, and approximate costs. It uses Python for data processing, SQLite for database management, and Streamlit to build an interactive dashboard.

## 👩‍💻 Team Members

1. **Sathvika Muli**
2. **Jnanitha Gota**
3. **Sarada**
4. **Rishitha Sri**

## 🎯 Project Objectives

- Collect and understand restaurant-related data.
- Clean and preprocess the dataset.
- Perform exploratory data analysis.
- Identify patterns in restaurant ratings, costs, and customer votes.
- Store and retrieve data using an SQLite database.
- Execute meaningful SQL queries.
- Develop an interactive dashboard to present findings visually.

## 🛠️ Technologies Used

| Technology | Purpose |
|---|---|
| Python | Core programming language |
| Pandas | Data manipulation and analysis |
| NumPy | Numerical operations |
| Matplotlib | Data visualization |
| Seaborn | Statistical visualization |
| Plotly | Interactive charts |
| SQLite | Database management |
| Streamlit | Interactive web application |
| Git & GitHub | Version control and project hosting |

## 📊 Dataset Description

The project uses a restaurant dataset containing **148 records** and the following original attributes:

- Restaurant Name
- Online Order Availability
- Table Booking Availability
- Restaurant Rating
- Customer Votes
- Approximate Cost for Two People
- Restaurant Type

The dataset is cleaned and transformed before analysis.

## 🧹 Data Preprocessing

The following preprocessing steps were performed:

- Checked for missing values.
- Checked and handled duplicate records.
- Standardized column names and text values.
- Converted restaurant ratings into numeric values.
- Converted votes and approximate costs into numeric formats.
- Encoded categorical variables.
- Identified potential outliers using the IQR method.

Potential vote outliers were retained because they may represent genuine restaurant popularity.

## 📈 Data Visualizations

The project includes the following visualizations:

1. Restaurants by Category
2. Restaurant Rating Distribution
3. Average Cost by Restaurant Category
4. Online Ordering Availability
5. Votes vs. Restaurant Rating

These visualizations