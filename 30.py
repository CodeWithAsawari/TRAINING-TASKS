#Q30. HospitalPatient class with multiple objects.
class HospitalPatient:
    def __init__(self, name, patient_id, fee):
        self.name = name
        self.patient_id = patient_id
        self.fee = fee

    def display(self):
        print("Patient Name:", self.name)
        print("Patient ID:", self.patient_id)
        print("Consultation Fee:", self.fee)
        print("------------------")

p1 = HospitalPatient("Rahul", 101, 500)
p2 = HospitalPatient("Priya", 102, 700)
p3 = HospitalPatient("Amit", 103, 600)

p1.display()
p2.display()
p3.display()