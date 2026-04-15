class Doctor:
    def __init__(self, name, specialization, experience_years, hospital_name):
        self.name = name
        self.specialization = specialization
        self.experience_years = experience_years
        self.hospital_name = hospital_name

    def __str__(self):
        return (
            f"Doctor(Name={self.name}, "
            f"Specialization={self.specialization}, "
            f"Experience={self.experience_years} years, "
            f"Hospital={self.hospital_name})"
        )