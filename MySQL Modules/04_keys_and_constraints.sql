-- MODULE 04: KEYS AND CONSTRAINTS
USE internship_practice;
CREATE TABLE IF NOT EXISTS key_departments (
 department_id INT PRIMARY KEY,
 department_name VARCHAR(60) UNIQUE NOT NULL
);
CREATE TABLE IF NOT EXISTS key_employees (
 employee_id INT AUTO_INCREMENT PRIMARY KEY,
 employee_name VARCHAR(80) NOT NULL,
 email VARCHAR(100) UNIQUE,
 salary DECIMAL(10,2) DEFAULT 15000 CHECK (salary >= 0),
 department_id INT,
 FOREIGN KEY (department_id) REFERENCES key_departments(department_id)
 ON UPDATE CASCADE ON DELETE SET NULL
);
CREATE TABLE IF NOT EXISTS student_courses (
 student_id INT, course_id INT, enrolled_on DATE,
 PRIMARY KEY(student_id, course_id)
);
-- Composite key and junction table support many-to-many relationships.
