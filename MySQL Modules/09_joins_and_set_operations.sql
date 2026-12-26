-- MODULE 09: JOINS AND SET OPERATIONS
USE internship_practice;
CREATE TABLE IF NOT EXISTS join_departments (
 department_id INT PRIMARY KEY, department_name VARCHAR(50)
);
CREATE TABLE IF NOT EXISTS join_employees (
 employee_id INT PRIMARY KEY, employee_name VARCHAR(50), department_id INT
);
INSERT INTO join_departments VALUES (1,'IT'),(2,'HR'),(3,'Sales')
ON DUPLICATE KEY UPDATE department_name=VALUES(department_name);
INSERT INTO join_employees VALUES (1,'Amit',1),(2,'Neha',1),(3,'Ravi',2),(4,'Sara',NULL)
ON DUPLICATE KEY UPDATE employee_name=VALUES(employee_name);
SELECT e.employee_name,d.department_name FROM join_employees e
INNER JOIN join_departments d ON e.department_id=d.department_id;
SELECT e.employee_name,d.department_name FROM join_employees e
LEFT JOIN join_departments d ON e.department_id=d.department_id;
SELECT e.employee_name,d.department_name FROM join_employees e
RIGHT JOIN join_departments d ON e.department_id=d.department_id;
SELECT e.employee_name,d.department_name FROM join_employees e CROSS JOIN join_departments d;
SELECT employee_name AS name FROM join_employees
UNION SELECT department_name FROM join_departments;
SELECT employee_name AS name FROM join_employees
UNION ALL SELECT department_name FROM join_departments;
