from datetime import date

from src.model.individual import Individual
from src.model.corporate import Corporate


def test_individual_age_calculation():
    individual = Individual(
        account_number="C010",
        name="Nina",
        surname="Patel",
        gender="Female",
        date_of_birth=date(2000, 6, 15),
        address="789 Elm St",
        contact_number="5556667777",
        email="nina@example.com",
        password="pwd789",
    )

    age = individual.work_out_age(today=date(2025, 6, 16))
    assert age == 25


def test_corporate_company_type():
    corporate = Corporate(
        account_number="C020",
        name="Tech Solutions",
        address="101 Corporate Blvd",
        contact_number="8889990000",
        email="info@techsolutions.com",
        password="pwd321",
        company_type="IT Services",
    )

    assert corporate.company_type == "IT Services"
    assert corporate.name == "Tech Solutions"
