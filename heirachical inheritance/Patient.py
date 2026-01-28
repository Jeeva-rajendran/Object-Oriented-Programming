from Hospital import hospital

class patient(hospital):
    def __init__(self, name, age, gender, contact_number, address,room_number,medical_history,admitted_date):
        super().__init__(name, age, gender, contact_number, address)
        self.room_number = room_number
        self.medical_history = medical_history
        self.admitted_date = admitted_date
    def patient_details(self):
        print("Patient Details")
        self.hospital_details()
        print(f"Room number : {self.room_number}\nMedical history : {self.medical_history}\nAdmitted date : {self.admitted_date}")

pat = patient("Akash",22,"Male",8596745986,"Bangalore",201,["Fever","Cough","Cold","Fracture"],"09-10-2025")
pat.patient_details()