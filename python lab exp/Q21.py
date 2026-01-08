# Write a Python class Book with attributes title, author, and price. 
# 1. Create a constructor to initialize these values. 
# 2. Write a method display_details() to display book information. 
# Create at least two book objects and display their details. 


class Book:
    def __init__(self, title, author, price):
        self.title = title
        self.author = author
        self.price = price
        
    def display_details(self):
        print(self.title, self.author, self.price)

b1 = Book("Python", "Guido", 500)
b2 = Book("Java", "James", 600)
b1.display_details()
b2.display_details()
