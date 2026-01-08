import sqlite3

connect=sqlite3.connect("student.db")
cursor=connect.cursor()

cursor.execute(""" CREATE TABLE IF NOT EXISTS student(
               name TEXT,
               age INT,
               grade TEXT
               )
             """)

cursor.execute("INSERT INTO student VALUES ('riya',20,'A')")
cursor.execute("INSERT INTO student VALUES ('aman',45,'C')")
cursor.execute("INSERT INTO student VALUES ('Neha', 19, 'A')")

connect.commit()

cursor.execute("SELECT * FROM student")
records = cursor.fetchall()

print("student records:")
for row in records:
    print(row)

connect.close()

