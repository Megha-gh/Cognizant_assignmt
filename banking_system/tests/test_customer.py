from datetime import date

from src.model.customer import Customer
from src.model.account import Account


def test_customer_add_account():
    customer = Customer("C001", "Alice", "123 St", "1112223333", "alice@example.com", "pwd123")
    account = Account("A001", "C001", date.today(), running_totals=50.0)
    customer.add_account(account)

    assert len(customer.accounts) == 1
    assert customer.accounts[0].account_number == "A001"


def test_customer_update_details():
    customer = Customer("C002", "Bob", "456 Rd", "2223334444", "bob@example.com", "pwd123")
    customer.update_details(name="Robert", address="789 St", email="bob2@example.com")

    assert customer.name == "Robert"
    assert customer.address == "789 St"
    assert customer.email == "bob2@example.com"


def test_total_number_of_customers():
    initial_count = Customer.total_number_of_customers()
    Customer("C003", "Carl", "1 Road", "9998887777", "carl@example.com", "pwd789")
    assert Customer.total_number_of_customers() == initial_count + 1
