Progress

Module 01 – MySQL Introduction and Setup
 Database fundamentals — databases, DBMS, RDBMS, tables, rows and columns
 MySQL environment — Server, client, Workbench/DBeaver and local connection
 SQL categories — DDL, DML, DQL, DCL and TCL
 Database navigation — SHOW DATABASES, USE, SHOW TABLES, DESCRIBE

Module 02 – Database Design and Data Types
 Relational modeling — entities, attributes, relationships and ER diagrams
 Numeric types — INT, BIGINT, DECIMAL, FLOAT and DOUBLE
 Text and temporal types — CHAR, VARCHAR, TEXT, DATE, TIME, DATETIME and TIMESTAMP
 Other types — BOOLEAN, ENUM, JSON, NULL and default values
 Normalization — 1NF, 2NF, 3NF, redundancy and referential integrity

Module 03 – DDL and Table Structure
 CREATE DATABASE and DROP DATABASE
 CREATE TABLE, column definitions and AUTO_INCREMENT
 ALTER TABLE — ADD, MODIFY, DROP COLUMN and RENAME
 DROP TABLE and TRUNCATE TABLE
 SHOW CREATE TABLE, DESCRIBE and INFORMATION_SCHEMA

Module 04 – Keys and Constraints
 PRIMARY KEY, UNIQUE and composite keys
 FOREIGN KEY, REFERENCES, ON DELETE and ON UPDATE
 NOT NULL, DEFAULT and CHECK
 One-to-one, one-to-many and many-to-many relationships; junction tables

Module 05 – DML and CRUD Operations
 INSERT INTO, multiple-row inserts and column lists
 SELECT, column selection and aliases
 UPDATE ... SET ... WHERE and previewing affected rows
 DELETE ... WHERE, safe filtering and transactions
 INSERT ... ON DUPLICATE KEY UPDATE

Module 06 – Filtering, Ordering and Pagination
 WHERE and comparison operators; AND, OR and NOT
 IN, BETWEEN, LIKE and wildcards
 IS NULL, IS NOT NULL and COALESCE()
 DISTINCT, ORDER BY, ASC and DESC
 LIMIT, OFFSET and deterministic ordering

Module 07 – Built-in SQL Functions
 String functions — CONCAT(), LENGTH(), CHAR_LENGTH(), SUBSTRING(), TRIM()
 Numeric functions — ROUND(), CEIL(), FLOOR(), ABS(), MOD()
 Date functions — NOW(), CURDATE(), DATE_ADD(), DATEDIFF(), DATE_FORMAT()
 Conditional expressions — CASE, IF(), IFNULL(), NULLIF()
 Type conversion — CAST() and CONVERT()

Module 08 – Aggregation and Grouping
 COUNT(), SUM(), AVG(), MIN() and MAX()
 GROUP BY and multiple grouping columns
 HAVING versus WHERE
 COUNT(*) versus COUNT(column), NULL handling and ONLY_FULL_GROUP_BY
 Conditional aggregation with SUM(CASE WHEN ... THEN ... END)

Module 09 – Joins and Set Operations
 INNER JOIN, LEFT JOIN and RIGHT JOIN
 CROSS JOIN, self-join and table aliases
 Multiple joins, join chains and ON conditions
 UNION and UNION ALL
 One-to-many cardinality, missing matches and anti-joins

Module 10 – Subqueries, CTEs and Window Functions
 Scalar, multi-row and correlated subqueries
 IN, EXISTS and NOT EXISTS
 Derived tables, WITH clause and recursive CTE concepts
 OVER(), PARTITION BY, ORDER BY, ROW_NUMBER() and RANK()
 DENSE_RANK(), LAG(), LEAD() and running totals

Module 11 – Views and Stored Programs
 CREATE VIEW, querying views and DROP VIEW
 CREATE PROCEDURE, CALL and IN/OUT parameters
 CREATE FUNCTION and return values
 BEFORE/AFTER triggers and scheduled event concepts
 DELIMITER, variables, IF statements and loops

Module 12 – Indexes and Query Performance
 Primary, unique, secondary and composite indexes
 CREATE INDEX, DROP INDEX and SHOW INDEX
 EXPLAIN, access types, rows examined and key selection
 Selective predicates, index order and avoiding unnecessary columns
 Read benefits, write overhead, pagination and N+1 queries

Module 13 – Transactions and Concurrency
 ACID properties
 START TRANSACTION, COMMIT, ROLLBACK and SAVEPOINT
 Read uncommitted, read committed, repeatable read and serializable
 Row locks, SELECT ... FOR UPDATE, deadlocks and retry
 InnoDB, autocommit and transactional versus implicit-commit DDL

Module 14 – Database Security and Maintenance
 CREATE USER, GRANT, REVOKE and least-privilege access
 Credentials in environment variables and TLS concepts
 Parameterized queries, input validation and SQL injection prevention
 mysqldump, restore into a test database and verification
 Schema changes, migrations and safe rollback planning

Module 15 – Python and MySQL Integration
 mysql-connector-python, connection configuration and cursors
 Parameterized CRUD — execute(), executemany(), placeholders and safe values
 fetchone(), fetchmany(), fetchall() and dictionary cursors
 commit(), rollback(), exception handling and resource cleanup
 Flask CRUD APIs, connection pooling and SQLAlchemy ORM concepts
 User/product/order relationships, pagination, constraints and validation
