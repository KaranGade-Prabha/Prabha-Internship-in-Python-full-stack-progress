-- MODULE 05: CRUD
USE internship_practice;
CREATE TABLE IF NOT EXISTS products (
 product_id INT PRIMARY KEY, product_name VARCHAR(80) NOT NULL,
 price DECIMAL(10,2), stock INT DEFAULT 0
);
INSERT INTO products VALUES
(1,'Keyboard',799,20),(2,'Mouse',399,35),(3,'Monitor',8500,10)
ON DUPLICATE KEY UPDATE product_name=VALUES(product_name),
 price=VALUES(price), stock=VALUES(stock);
SELECT * FROM products;
SELECT product_name, price AS product_price FROM products;
-- Preview before changing/deleting rows.
SELECT * FROM products WHERE product_id=2;
UPDATE products SET price=449 WHERE product_id=2;
SELECT * FROM products WHERE product_id=3;
DELETE FROM products WHERE product_id=3;
-- Upsert: INSERT ... ON DUPLICATE KEY UPDATE.
