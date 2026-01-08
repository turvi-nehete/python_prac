# Write a Python program that: 
# 1. Creates an employees table with fields: id, name, salary. 
# 2. Inserts at least two employee records. 
# 3. Updates the salary of one employee. 
# 4. Deletes one employee record by name. 
# 5. Displays all remaining records. 
# Use DDL (CREATE TABLE) and DML (INSERT, UPDATE, DELETE, SELECT). 
# Use sqlite3 with commit and close statements properly. 

import sqlite3

connect = sqlite3.connect("employees.db")
cursor = connect.cursor()

cursor.execute(""" CREATE TABLE IF NOT EXISTS employees (
                    id INTEGER,
                    name TEXT,
                    salary INTEGER
                    )
               """)

cursor.execute("INSERT INTO employees VALUES (1, 'Riya', 50000)")
cursor.execute("INSERT INTO employees VALUES (2, 'Aman', 60000)")

connect.commit()

cursor.execute("UPDATE employees SET salary = 65000 WHERE name = 'Riya'")
connect.commit()

cursor.execute("DELETE FROM employees WHERE name = 'Aman'")
connect.commit()

cursor.execute("SELECT * FROM employees")
records = cursor.fetchall()

print("Remaining Employee Records:")
for row in records:
    print(row)

connect.close()
