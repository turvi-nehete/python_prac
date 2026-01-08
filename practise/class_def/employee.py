class Employee:
    def __init__ (self,name,emp_id,sal):
        self.name=name
        self.emp_id=emp_id
        self.sal=sal
    
    def show_details(self):
        print(self.name,self.emp_id,self.sal)
    
    def inc_sal(self,p):
        inc=self.sal*p/100
        self.sal += inc

e1 = Employee("Riya", 101, 50000)
e2 = Employee("Aman", 102, 60000)
e1.show_details()
e2.show_details()

e1.inc_sal(10)
e2.inc_sal(15)

print("\nAfter Salary Increment:\n")

# Show details after increment
e1.show_details()
e2.show_details()
