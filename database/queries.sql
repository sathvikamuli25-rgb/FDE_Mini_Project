
-- QUERY 1: Total number of restaurants

SELECT COUNT(*) AS total_restaurants
FROM restaurants;


-- QUERY 2: Average restaurant rating

SELECT ROUND(AVG(rating), 2) AS average_rating
FROM restaurants;


-- QUERY 3: Top 10 highest-rated restaurants

SELECT restaurant_name, rating, votes
FROM restaurants
ORDER BY rating DESC, votes DESC
LIMIT 10;


-- QUERY 4: Number of restaurants in each category

SELECT restaurant_type, COUNT(*) AS total_restaurants
FROM restaurants
GROUP BY restaurant_type
ORDER BY total_restaurants DESC;


-- QUERY 5: Average cost by restaurant category

SELECT restaurant_type,
       ROUND(AVG(approx_cost_for_two), 2) AS average_cost
FROM restaurants
GROUP BY restaurant_type
ORDER BY average_cost DESC;


-- QUERY 6: Online ordering availability

SELECT online_order, COUNT(*) AS total_restaurants
FROM restaurants
GROUP BY online_order;


-- QUERY 7: Restaurants with the highest number of votes

SELECT restaurant_name, votes, rating
FROM restaurants
ORDER BY votes DESC
LIMIT 10;
