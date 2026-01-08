# Create a class Employee with attributes like name and salary. 
# Create two subclasses Manager and Developer that inherit from Employee and have their 
# own extra method show_role() that displays their roles. 
# Demonstrate polymorphism by calling the same method (show_role()) from different objects. 
 
class Employee:
    def __init__(self, name, salary):
        self.name = name
        self.salary = salary


class Manager(Employee):
    def show_role(self):
        print(self.name, "is a Manager")


class Developer(Employee):
    def show_role(self):
        print(self.name, "is a Developer")


e1 = Manager("Riya", 80000)
e2 = Developer("Aman", 60000)

e1.show_role()
e2.show_role()

 
 