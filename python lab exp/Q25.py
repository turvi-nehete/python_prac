# Create a base class Vehicle with attributes brand and year. 
# Create derived classes Car and Bike which add specific attributes like model for Car and type 
# for Bike. 
# Write methods to display all details. 
 
# Use constructors and method overriding. 
 
class Vehicle:
    def __init__(self, brand, year):
        self.brand = brand
        self.year = year

    def display_details(self):
        print("Brand:", self.brand)
        print("Year:", self.year)


class Car(Vehicle):
    def __init__(self, brand, year, model):
        super().__init__(brand, year)
        self.model = model

    def display_details(self):   
        super().display_details()
        print("Model:", self.model)


class Bike(Vehicle):
    def __init__(self, brand, year, bike_type):
        super().__init__(brand, year)
        self.bike_type = bike_type

    def display_details(self):   
        super().display_details()
        print("Type:", self.bike_type)


c = Car("Toyota", 2022, "Innova")
b = Bike("Honda", 2021, "Sports")

c.display_details()
b.display_details()

