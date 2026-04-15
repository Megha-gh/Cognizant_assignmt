class HealthView:

    @staticmethod
    def display_doctors(doctors):
        print("\n========== Doctor Details ==========")
        if not doctors:
            print("No doctors available")
            return

        for doctor in doctors:
            print(
                f"Name           : {doctor.name}\n"
                f"Specialization : {doctor.specialization}\n"
                f"Experience     : {doctor.experience_years} years\n"
                f"Hospital       : {doctor.hospital_name}\n"
                "-----------------------------------"
            )

    @staticmethod
    def display_patients(patients):
        print("\n========== Patient Details ==========")
        if not patients:
            print("No patients available")
            return

        for patient in patients:
            doctor_info = (
                patient.doctor_name
                if patient.doctor_name
                else "No doctor available for this patient"
            )

            print(
                f"Patient ID : {patient.patient_id}\n"
                f"Name       : {patient.name}\n"
                f"Age        : {patient.age}\n"
                f"Disease    : {patient.disease}\n"
                f"Doctor     : {doctor_info}\n"
                "-----------------------------------"
            )

