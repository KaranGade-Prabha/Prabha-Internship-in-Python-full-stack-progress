-- MODULE 11: VIEWS AND STORED PROGRAMS
USE internship_practice;
CREATE OR REPLACE VIEW available_products AS
SELECT product_id,product_name,price FROM products WHERE stock>0;
SELECT * FROM available_products;
DELIMITER //
CREATE PROCEDURE GetProducts()
BEGIN SELECT * FROM products; END //
CREATE PROCEDURE GetProductsByPrice(IN min_price DECIMAL(10,2))
BEGIN SELECT * FROM products WHERE price>=min_price; END //
CREATE FUNCTION AddTax(price DECIMAL(10,2))
RETURNS DECIMAL(10,2) DETERMINISTIC RETURN price*1.18 //
DELIMITER ;
CALL GetProducts();
CALL GetProductsByPrice(500);
SELECT AddTax(100);
-- DELIMITER is a MySQL client command; use Workbench/DBeaver.
