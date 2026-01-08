 
# Create a class BankAccount with attributes account_holder, account_number, and balance. 
 
# 1. Use a constructor to initialize them. 
# 2. Write methods deposit(amount) and withdraw(amount) to update the balance. 
# 3. Also add a method display_balance() to show current balance. 
# Create one object and perform deposit and withdrawal operations. 

class BankAccount:
    def __init__(self, account_holder, account_number, balance):
        self.account_holder = account_holder
        self.account_number = account_number
        self.balance = balance

    def deposit(self, amount):
        self.balance += amount
        print("Deposited:", amount)

    def withdraw(self, amount):
        if amount <= self.balance:
            self.balance -= amount
            print("Withdrawn:", amount)
        else:
            print("Balance is low")

    def display_balance(self):
        print("Current Balance:", self.balance)


# Create object
b1 = BankAccount("Raghu", 1221, 300000)

# Perform operations
b1.display_balance()
b1.deposit(200)
b1.withdraw(200)
b1.display_balance()

        
        