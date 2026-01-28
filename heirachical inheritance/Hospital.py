class hospital:
    hospital_name = "Jayadeva hospital"
    def __init__(self,name,age,gender,contact_number,address):
        self.name=name
        self.age=age
        self.gender=gender
        self.contact_number=contact_number
        self.address=address
    def hospital_details(self):
        print(f"Hospital Name : {self.hospital_name} \nName : {self.name} \nAge : {self.age} \nGender : {self.gender} \nContact Number : {self.contact_number} \nAddress : {self.address}")

        