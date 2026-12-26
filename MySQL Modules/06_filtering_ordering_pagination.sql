-- MODULE 06: FILTERING AND SORTING
USE internship_practice;
SELECT * FROM products WHERE price > 500;
SELECT * FROM products WHERE price >= 400 AND stock > 0;
SELECT * FROM products WHERE product_name IN ('Mouse','Keyboard');
SELECT * FROM products WHERE price BETWEEN 300 AND 1000;
SELECT * FROM products WHERE product_name LIKE 'M%';
SELECT * FROM products WHERE product_name IS NOT NULL;
SELECT COALESCE(NULL,'No value');
SELECT DISTINCT stock FROM products;
SELECT * FROM products ORDER BY price DESC, product_id ASC;
SELECT * FROM products ORDER BY product_id LIMIT 5 OFFSET 0;
