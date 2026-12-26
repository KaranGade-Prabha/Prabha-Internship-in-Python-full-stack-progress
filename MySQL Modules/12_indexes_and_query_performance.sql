-- MODULE 12: INDEXES AND PERFORMANCE
USE internship_practice;
CREATE INDEX idx_product_name ON products(product_name);
CREATE INDEX idx_price_stock ON products(price,stock);
SHOW INDEX FROM products;
EXPLAIN SELECT * FROM products WHERE product_name='Keyboard';
DROP INDEX idx_product_name ON products;
-- Indexes can improve reads but add storage and write overhead.
-- Select only needed columns; use selective filters; avoid N+1 queries.
