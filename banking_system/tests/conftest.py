import pytest
from datetime import date

from src.app import Menu
from src.model.individual import Individual
from src.model.corporate import Corporate


@pytest.fixture
def menu():
    return Menu()


@pytest.fixture
def individual_customer():
    return Individual(
        account_number="C001",
        name="Alice",
        surname="Smith",
        gender="Female",
        date_of_birth=date(1990, 1, 1),
        address="123 Main St",
        contact_number="1112223333",
        email="alice@example.com",
        password="pwd123",
    )


@pytest.fixture
def corporate_customer():
    return Corporate(
        account_number="C002",
        name="Acme Corp",
        address="500 Business Rd",
        contact_number="9998887777",
        email="sales@acme.com",
        password="pwd456",
        company_type="Manufacturing",
    )
