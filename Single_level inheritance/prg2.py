from prg1 import appliance

class WashingMachine(appliance):
    def __init__(self, brand, model, energy_rating, color, power, orientation, Weight):
        #Constructor Chaining -> super() or Class_name
        #super() we don't have to pass self as a first argument because it automatically/internally calls the parent class self.
        #If we have a multiple parent class that time we have to use second method.
        appliance.__init__(self,brand, model, energy_rating, color, power) #Constructor Chaining
        
        self.drum_orientation = orientation
        self.weight = Weight

    def wm_info(self):
        print(f"Manufacturing Country: {self.M_country}")
        print(f"Category: {self.Category}")
        print(f"Brand: {self.brand}")
        print(f"Model: {self.model}")
        print(f"Color: {self.color}")
        print(f"Energy_rating: {self.energy_rating}")
        print(f"Power: {self.power}")
        print(f"Drum Orientation: {self.drum_orientation}")
        print(f"Weight: {self.weight}")
        
S1 = WashingMachine("LG", "Ql", "Black", "A++", "300w", "Vertical", "7.5Kg")
S1.wm_info()