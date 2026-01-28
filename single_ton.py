class battery:
    battery_type = "Lithium"
    id = None
    def __init__(self,capacity,voltage,charge_level):
        self.capacity = capacity
        self.voltage = voltage
        self.charge_level = charge_level
        if battery.id == None:
            battery.id = self
        else:
            raise Exception ("This is single ton class")
    def battery_details(self):
        print(f"Capacity : {self.capacity}")
        print(f"Voltage : {self.voltage}")
        print(f"Charge Level : {self.charge_level}")

class mobile:
    mobile_count = 1
    def __init__(self,brand,color):
        self.brand = brand
        self.color = color
    
    def mobile_details(self):
        print(f"Brand : {self.brand}")
        print(f"Color : {self.color}")

    b = battery()
        
