-- MODULE 10: SUBQUERIES, CTEs AND WINDOWS
USE internship_practice;
SELECT product_name,price FROM products
WHERE price > (SELECT AVG(price) FROM products);
SELECT product_name FROM products WHERE product_id IN
(SELECT product_id FROM products WHERE stock>0);
SELECT d.department_name FROM join_departments d
WHERE EXISTS (SELECT 1 FROM join_employees e WHERE e.department_id=d.department_id);
WITH product_summary AS (SELECT product_name,price FROM products)
SELECT * FROM product_summary WHERE price>500;
SELECT salesperson,region,amount,
 ROW_NUMBER() OVER(PARTITION BY region ORDER BY amount DESC) AS row_num,
 RANK() OVER(PARTITION BY region ORDER BY amount DESC) AS sales_rank,
 DENSE_RANK() OVER(PARTITION BY region ORDER BY amount DESC) AS dense_rank
FROM sales;
SELECT salesperson,amount,
 LAG(amount) OVER(ORDER BY sale_id) AS previous_amount,
 LEAD(amount) OVER(ORDER BY sale_id) AS next_amount
FROM sales;
SELECT sale_id,amount,SUM(amount) OVER(ORDER BY sale_id) AS running_total FROM sales;
