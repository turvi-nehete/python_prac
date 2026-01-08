# Create a class Employee with attributes name, employee_id, and salary. 
# 1. Write a constructor to initialize these. 
# 2. Add a method show_details() to display employee details. 
# 3. Add a method increment_salary() to increase the salary by a given percentage. 
# Create at least two employee objects and apply salary increment. 

class Employee:
    def __init__(self, name, employee_id, salary):
        self.name = name
        self.employee_id = employee_id
        self.salary = salary

    def show_details(self):
        print("Name:", self.name)
        print("Employee ID:", self.employee_id)
        print("Salary:", self.salary)

    def increment_salary(self, percentage):
        increment = self.salary * percentage / 100
        self.salary += increment


e1 = Employee("Riya", 101, 50000)
e2 = Employee("Aman", 102, 60000)

e1.show_details()
e2.show_details()

e1.increment_salary(10)
e2.increment_salary(15)

print("\nAfter Salary Increment:\n")

e1.show_details()
e2.show_details()
