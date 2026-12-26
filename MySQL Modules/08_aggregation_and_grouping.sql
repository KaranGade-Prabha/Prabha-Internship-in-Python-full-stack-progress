-- MODULE 08: AGGREGATION
USE internship_practice;
CREATE TABLE IF NOT EXISTS sales (
 sale_id INT PRIMARY KEY, salesperson VARCHAR(60),
 region VARCHAR(40), amount DECIMAL(10,2)
);
INSERT INTO sales VALUES
(1,'Asha','Pune',12000),(2,'Ravi','Pune',15000),
(3,'Neha','Mumbai',18000),(4,'Asha','Mumbai',9000)
ON DUPLICATE KEY UPDATE amount=VALUES(amount);
SELECT COUNT(*), SUM(amount), AVG(amount), MIN(amount), MAX(amount) FROM sales;
SELECT region, COUNT(*), SUM(amount) FROM sales GROUP BY region;
SELECT region, SUM(amount) FROM sales GROUP BY region HAVING SUM(amount)>20000;
SELECT salesperson, SUM(CASE WHEN amount>=12000 THEN 1 ELSE 0 END)
FROM sales GROUP BY salesperson;
-- WHERE filters rows; HAVING filters groups.
