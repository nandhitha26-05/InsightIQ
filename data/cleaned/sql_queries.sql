USE insightiq;
SHOW TABLES;
SELECT SUM(sales) AS Total_Sales
FROM superstore;
SELECT SUM(profit) AS Total_Profit
FROM superstore;
SELECT product_name, SUM(sales) AS Total_Sales
FROM superstore
GROUP BY product_name
ORDER BY Total_Sales DESC
LIMIT 10;
SELECT category, SUM(sales) AS Total_Sales
FROM superstore
GROUP BY category;
SELECT customer_name, SUM(sales) AS Total_Sales
FROM superstore
GROUP BY customer_name
ORDER BY Total_Sales DESC
LIMIT 10;