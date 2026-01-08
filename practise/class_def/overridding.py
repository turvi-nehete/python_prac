class shape:
    def area(self):
        pass

class rect(shape):
    def __init__ (self,length,breadth):
        self.length= length
        self.breath=breadth
    def area(self):
        print("area of rect:",self.length*self.breath)

class Circle(shape):
    def __init__(self, radius):
        self.radius = radius

    def area(self):   # overridden method
        print("area of circle: ",(3.14 * self.radius * self.radius))  

s1 = rect(5, 4)
s2 = Circle(3)

s1.area()
s2.area()

