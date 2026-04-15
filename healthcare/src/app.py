from model.doctor import Doctor
from model.patient import Patient
from store.healthstore import HealthcareStore
from view.healthview import HealthView


def main():
    # Create store object
    store = HealthcareStore()

    # -------------------------------
    # Add Doctors (8 doctors)
    # -------------------------------
    store.add_doctor(Doctor("Dr. Anil Kumar", "Cardiology", 15, "City Hospital"))
    store.add_doctor(Doctor("Dr. Meera Nair", "Neurology", 10, "Apollo Hospital"))
    store.add_doctor(Doctor("Dr. Rajesh Menon", "Orthopedics", 18, "Medical Trust"))
    store.add_doctor(Doctor("Dr. Suman Rao", "Dermatology", 8, "Aster Medcity"))
    store.add_doctor(Doctor("Dr. Joseph Mathew", "Pediatrics", 12, "Lakeshore Hospital"))
    store.add_doctor(Doctor("Dr. Kavitha Iyer", "Gynecology", 14, "Amrita Hospital"))
    store.add_doctor(Doctor("Dr. Arun Das", "ENT", 9, "Lourdes Hospital"))
    store.add_doctor(Doctor("Dr. Neha Singh", "Psychiatry", 11, "Sunrise Hospital"))

    # -------------------------------
    # Add Patients (8 patients)
    # -------------------------------
    store.add_patient(Patient(101, "Rahul Sharma", 32, "Heart Pain"))
    store.add_patient(Patient(102, "Anita Verma", 26, "Migraine"))
    store.add_patient(Patient(103, "Mohit Das", 45, "Knee Pain"))
    store.add_patient(Patient(104, "Sneha Pillai", 29, "Skin Allergy"))
    store.add_patient(Patient(105, "Arjun R", 52, "Chest Discomfort"))
    store.add_patient(Patient(106, "Pooja Menon", 5, "Fever"))
    store.add_patient(Patient(107, "Kiran S", 38, "Hearing Issue"))
    store.add_patient(Patient(108, "Ramesh G", 40, "Depression"))

    # -------------------------------
    # Map Patients to Doctors
    # (Doctor name based mapping)
    # -------------------------------
    store.assign_patient_to_doctor(101, "Dr. Anil Kumar")
    store.assign_patient_to_doctor(102, "Dr. Meera Nair")
    store.assign_patient_to_doctor(103, "Dr. Rajesh Menon")
    store.assign_patient_to_doctor(104, "Dr. Suman Rao")
    store.assign_patient_to_doctor(106, "Dr. Joseph Mathew")
    store.assign_patient_to_doctor(107, "Dr. Arun Das")
    store.assign_patient_to_doctor(108, "Dr. Neha Singh")

    # Patient 105 deliberately NOT mapped
    # → should show "No doctor available for this patient"

    # -------------------------------
    # Display Output using View
    # -------------------------------
    HealthView.display_doctors(store.get_doctors())
    HealthView.display_patients(store.get_patients())


if __name__ == "__main__":
    main()
