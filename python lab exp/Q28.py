# Create a base class BankAccount with basic attributes like account_holder, balance. 
# Create two subclasses SavingsAccount and CurrentAccount with methods specific to their 
# type (e.g., interest calculation for savings, overdraft limit for current). 
# Use inheritance and additional methods in subclasses. 

class BankAccount:
    def __init__(self, account_holder, balance):
        self.account_holder = account_holder
        self.balance = balance


class SavingsAccount(BankAccount):
    def calculate_interest(self):
        interest = self.balance * 0.05
        print("Interest:", interest)


class CurrentAccount(BankAccount):
    def overdraft_limit(self):
        print("Overdraft limit: 5000")


s = SavingsAccount("Raghu", 50000)
c = CurrentAccount("Neha", 30000)

s.calculate_interest()
c.overdraft_limit()
