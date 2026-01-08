class Vehicle:
    def __init__(self,brand, year):
        self.brand=brand
        self.year=year
    
    def display_details(self):
        print("Brand:", self.brand)
        print("Year:", self.year)

class Car(Vehicle):
    def __init__(self,brand,year,model):
        super().__init__(brand,year)
        self.model= model

    def display_details(self):   
        super().display_details()
        print("Model:", self.model)

class Bike(Vehicle):
    def __init__ (self,brand,year,type):
        super().__init__(brand,year)
        self.type= type

    def display_details(self):   
        super().display_details()
        print("type:", self.type)

c = Car("Toyota", 2022, "Innova")
b = Bike("Honda", 2021, "Sports")

c.display_details()
b.display_details()
