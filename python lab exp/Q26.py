# Create a base class Shape with a method area(). 
# Create derived classes Rectangle and Circle that override the area() method to calculate area 
# appropriately. 
# Use method overriding (polymorphism). 
 
 
class Shape:
    def area(self):
        pass


class Rectangle(Shape):
    def __init__(self, length, breadth):
        self.length = length
        self.breadth = breadth

    def area(self):   # overridden method
        return self.length * self.breadth


class Circle(Shape):
    def __init__(self, radius):
        self.radius = radius

    def area(self):   # overridden method
        return 3.14 * self.radius * self.radius


s1 = Rectangle(5, 4)
s2 = Circle(3)

print("Rectangle Area:", s1.area())
print("Circle Area:", s2.area())
