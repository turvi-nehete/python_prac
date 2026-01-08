# Create a Python program to: 1. Connect to an SQLite database.
# 2. Create a students table (if it doesn’t exist).
# 3. Insert at least 3 student records (name, age, grade). 
# 4. Fetch and display all student records. Use DDL (CREATE TABLE) 
# and DML (INSERT, SELECT) commands. Use sqlite3 module in Python.

import sqlite3

connect = sqlite3.connect("students.db")  # 1. Connect to SQLite database (creates file if it does not exist)
cursor = connect.cursor()# Create a cursor object to execute SQL commands

cursor.execute(""" CREATE TABLE IF NOT EXISTS students (
                    name TEXT,
                    age INTEGER,
                    grade TEXT
                     )
              """)

cursor.execute("INSERT INTO students VALUES ('Riya', 20, 'A')")
cursor.execute("INSERT INTO students VALUES ('Aman', 21, 'B')")
cursor.execute("INSERT INTO students VALUES ('Neha', 19, 'A')")

connect.commit()

# 4. Fetch and display all student records using SELECT
cursor.execute("SELECT * FROM students")
records = cursor.fetchall()

print("Student Records:")
for row in records:
    print(row)

connect.close()
