class Patient:
    def __init__(self, patient_id, name, age, disease):
        self.patient_id = patient_id
        self.name = name
        self.age = age
        self.disease = disease
        self.doctor_name = None

    def assign_doctor(self, doctor_name):
        self.doctor_name = doctor_name

    def __str__(self):
        doctor_info = (
            self.doctor_name
            if self.doctor_name
            else "No doctor available for this patient"
        )

        return (
            f"Patient(ID={self.patient_id}, "
            f"Name={self.name}, "
            f"Age={self.age}, "
            f"Disease={self.disease}, "
            f"Doctor={doctor_info})"
        )