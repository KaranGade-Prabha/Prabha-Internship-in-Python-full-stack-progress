-- MODULE 01: INTRODUCTION AND SETUP
SELECT VERSION();
SHOW DATABASES;
CREATE DATABASE IF NOT EXISTS internship_practice;
USE internship_practice;
SHOW TABLES;
CREATE TABLE IF NOT EXISTS demo_students (
 student_id INT PRIMARY KEY, student_name VARCHAR(50)
);
DESCRIBE demo_students;
-- SQL categories: DDL, DML, DQL, DCL, TCL.
