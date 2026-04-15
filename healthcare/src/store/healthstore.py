from model.doctor import Doctor
from model.patient import Patient


class HealthcareStore:
    def __init__(self):
        self._doctors = []
        self._patients = []

    def add_doctor(self, doctor: Doctor):
        self._doctors.append(doctor)

    def add_patient(self, patient: Patient):
        self._patients.append(patient)

    def get_doctors(self):
        return list(self._doctors)

    def get_patients(self):
        return list(self._patients)

    def find_doctor_by_name(self, name: str):
        for doctor in self._doctors:
            if doctor.name == name:
                return doctor
        return None

    def find_patient_by_id(self, patient_id: int):
        for patient in self._patients:
            if patient.patient_id == patient_id:
                return patient
        return None

    def assign_patient_to_doctor(self, patient_id: int, doctor_name: str):
        patient = self.find_patient_by_id(patient_id)
        doctor = self.find_doctor_by_name(doctor_name)

        if patient is None:
            raise ValueError(f"Patient with id {patient_id} not found")
        if doctor is None:
            raise ValueError(f"Doctor with name '{doctor_name}' not found")

        patient.assign_doctor(doctor.name)
