"""MODULE 15: PYTHON AND MYSQL INTEGRATION
Install: py -m pip install mysql-connector-python
Set MYSQL_HOST, MYSQL_USER, MYSQL_PASSWORD, MYSQL_DATABASE environment variables.
"""
import os
import mysql.connector
from mysql.connector import Error

def main():
    connection = None
    cursor = None
    try:
        connection = mysql.connector.connect(
            host=os.getenv("MYSQL_HOST", "localhost"),
            user=os.getenv("MYSQL_USER", "root"),
            password=os.getenv("MYSQL_PASSWORD", ""),
            database=os.getenv("MYSQL_DATABASE", "internship_practice")
        )
        cursor = connection.cursor()

        # Parameterized INSERT: never build SQL using string concatenation.
        query = """INSERT INTO products(product_id, product_name, price, stock)
                   VALUES(%s, %s, %s, %s)
                   ON DUPLICATE KEY UPDATE product_name=VALUES(product_name),
                   price=VALUES(price), stock=VALUES(stock)"""
        cursor.execute(query, (101, "Practice Notebook", 75.00, 25))
        connection.commit()

        cursor.execute("SELECT product_id, product_name, price, stock FROM products")
        for row in cursor.fetchall():
            print(row)
        # Also practise fetchone() and fetchmany(5).
    except Error as error:
        if connection and connection.is_connected():
            connection.rollback()
        print("Database error:", error)
    finally:
        if cursor:
            cursor.close()
        if connection and connection.is_connected():
            connection.close()

if __name__ == "__main__":
    main()
