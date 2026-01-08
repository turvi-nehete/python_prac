import sqlite3

connect=sqlite3.connect("employee.db")
cursor=connect.cursor()

cursor.execute(""" CREATE TABLE IF NOT EXISTS employee(
               id INTEGER,
               name TEXT,
               salary INTEGER 
               )
             """)

cursor.execute("INSERT INTO employee VALUES (1,'cookie',45000)")
cursor.execute("INSERT INTO employee VALUES (2,'cookiedookie',80000)")
connect.commit()

cursor.execute("UPDATE employee SET salary=2000000 WHERE name='cookie'")
connect.commit()

cursor.execute("DELETE FROM employee WHERE name= 'cookiedookie'")
connect.commit()

cursor.execute("SELECT * FROM employee")
record= cursor.fetchall()

for row in record:
    print(row)

connect.close()
