# Write a class Rectangle with attributes length and breadth. 
# 1. Write a constructor to initialize dimensions. 
# 2. Write methods to calculate and return the area and perimeter of the rectangle. 
# Create an object and display area and perimeter. 

# class Rectangle:
#     def __init__(self, length, breadth):
#         self.length =length 
#         self.breadth = breadth

#     def area(length,breadth):
#         return (length* breadth)

#     def perimeter(length, breadth):
#         return length+breadth
           
#     def display_details(self):
#         print(self.area, self.perimeter)

# b1 = Rectangle(800, 500)
# b2 = Rectangle(1700, 800)
# b1.display_details()
# b2.display_details()

class Rectangle:
    def __init__(self, length, breadth):
        self.length = length
        self.breadth = breadth

    def area(self):
        return self.length * self.breadth

    def perimeter(self):
        return 2 * (self.length + self.breadth)

    def display_details(self):
        print("Area:", self.area())
        print("Perimeter:", self.perimeter())


b1 = Rectangle(800, 500)
b2 = Rectangle(1700, 800)

b1.display_details()
b2.display_details()

