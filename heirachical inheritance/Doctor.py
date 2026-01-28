from Hospital import hospital

class doctor(hospital):

    def __init__(self, name, age, gender, contact_number, address,specialization,license,year_of_experience,availability):
        super().__init__(name, age, gender, contact_number, address)
        self.specialization = specialization
        self.license = license
        self.year_of_experience = year_of_experience
        self.availability = availability
    def doctor_details(self):
        print("Doctor Details")
        self.hospital_details()
        print(f"Doctor specialization :{self.specialization} \nLicense : {self.license} \nYear_of_Expericense : {self.year_of_experience} \n Availability : {self.availability}")

doc = doctor("Suresh",35,"Male",8956847589,"Bangalore","Ortho",True,5,"Mon-Wed-Fri")
doc.doctor_details()
