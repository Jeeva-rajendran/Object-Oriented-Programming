# Generalized Class
class Vehicle:
    def __init__(self, brand, model):
        self.brand = brand
        self.model = model
    
    def basic_info(self):
        return f"{self.brand} {self.model} is a vehicle."

# Specialized Class 1
class Car(Vehicle):
    def __init__(self, brand, model, seats):
        super().__init__(brand, model)
        self.seats = seats
    
    def car_details(self):
        return f"{self.brand} {self.model} has {self.seats} seats."

# Specialized Class 2
class Bike(Vehicle):
    def __init__(self, brand, model, has_gear):
        super().__init__(brand, model)
        self.has_gear = has_gear
    
    def bike_details(self):
        gear_info = "with gear" if self.has_gear else "without gear"
        return f"{self.brand} {self.model} is a bike {gear_info}."
        

v = Vehicle("GenericBrand", "ModelX")
print(v.basic_info())

c = Car("Toyota", "Camry", 5)
print(c.car_details())
# print(c.basic_info())

b = Bike("Hero", "Splendor", True)
print(b.bike_details())
# print(b.basic_info())
