-- MODULE 03: DDL
CREATE DATABASE IF NOT EXISTS ddl_practice;
USE ddl_practice;
CREATE TABLE employees (
 employee_id INT PRIMARY KEY AUTO_INCREMENT,
 employee_name VARCHAR(80) NOT NULL,
 email VARCHAR(100), salary DECIMAL(10,2)
);
ALTER TABLE employees ADD city VARCHAR(50);
ALTER TABLE employees MODIFY employee_name VARCHAR(100) NOT NULL;
ALTER TABLE employees RENAME COLUMN city TO location;
ALTER TABLE employees DROP COLUMN location;
DESCRIBE employees;
SHOW CREATE TABLE employees;
-- Practice only: TRUNCATE TABLE employees; DROP TABLE employees;
