from Hospital import hospital

class nurse(hospital):
    def __init__(self, name, age, gender, contact_number, address,assigned_ward,shift,employee_id,year_of_service):
        super().__init__(name, age, gender, contact_number, address)
        self.assigned_ward = assigned_ward
        self.shift = shift
        self.employee_id = employee_id
        self.year_of_service = year_of_service
    def nurse_details(self):
        print("Nurse Details")
        self.hospital_details()
        print(f"Assignment Ward : {self.assigned_ward}\nShift : {self.shift}\nEmployee id : {self.employee_id}\nYear of Service : {self.year_of_service}")
    
nur = nurse("Janaki",25,"Female",9868575896,"Bangalore","General Ward","Night","P03457U8I",3)
nur.nurse_details()