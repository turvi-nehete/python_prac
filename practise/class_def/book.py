class Book:
    def __init__(self, title, author,price):
        self.title=title
        self.author= author
        self.price=price 
    def display_details(self):
        print(self.title,self.author,self.price)

b1=Book("python","abc",1000)
b2=Book("Java","james",2000)
b1.display_details()
b2.display_details()