-- MODULE 02: DESIGN AND DATA TYPES
USE internship_practice;
CREATE TABLE IF NOT EXISTS departments (
 department_id INT PRIMARY KEY,
 department_name VARCHAR(60) NOT NULL
);
CREATE TABLE IF NOT EXISTS design_students (
 student_id INT PRIMARY KEY,
 student_name VARCHAR(80) NOT NULL,
 age INT, fees DECIMAL(10,2), percentage FLOAT,
 is_active BOOLEAN DEFAULT TRUE, admission_date DATE,
 created_at DATETIME, course_type ENUM('BE','Diploma','BSc'),
 extra_details JSON, department_id INT,
 FOREIGN KEY (department_id) REFERENCES departments(department_id)
);
-- Normalization reduces repeated data; foreign keys maintain relationships.
