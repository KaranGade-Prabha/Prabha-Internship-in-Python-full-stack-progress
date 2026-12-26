-- MODULE 13: TRANSACTIONS AND CONCURRENCY
USE internship_practice;
CREATE TABLE IF NOT EXISTS bank_accounts (
 account_id INT PRIMARY KEY, holder_name VARCHAR(60),
 balance DECIMAL(12,2)
) ENGINE=InnoDB;
INSERT INTO bank_accounts VALUES (1,'Asha',5000),(2,'Ravi',3000)
ON DUPLICATE KEY UPDATE balance=VALUES(balance);
-- ACID = Atomicity, Consistency, Isolation, Durability.
START TRANSACTION;
UPDATE bank_accounts SET balance=balance-500 WHERE account_id=1;
UPDATE bank_accounts SET balance=balance+500 WHERE account_id=2;
SELECT * FROM bank_accounts;
ROLLBACK; -- Use COMMIT instead when you want to save.
START TRANSACTION;
UPDATE bank_accounts SET balance=balance-100 WHERE account_id=1;
SAVEPOINT after_debit;
UPDATE bank_accounts SET balance=balance+100 WHERE account_id=2;
ROLLBACK TO SAVEPOINT after_debit;
ROLLBACK;
START TRANSACTION;
SELECT * FROM bank_accounts WHERE account_id=1 FOR UPDATE;
ROLLBACK;
-- InnoDB supports transactions and row-level locks.
