import pytest
from datetime import date

from src.app import Menu
from src.exceptions import (
    AccountNotFoundException,
    CustomerNotFoundException,
    InvalidLoginException,
    TransactionErrorException,
)
from src.model.individual import Individual


def test_menu_add_and_open_account(menu, individual_customer):
    menu.add_customer(individual_customer)
    account = menu.open_account(
        customer_id=individual_customer.account_number,
        account_number="A100",
        account_type="savings",
        open_date=date.today(),
        initial_balance=100.0,
        rate_or_limit=1.5,
    )

    assert account.account_number == "A100"
    assert account.owner_id == individual_customer.account_number
    assert account.running_totals == 100.0


def test_menu_login_logout(menu, individual_customer):
    menu.add_customer(individual_customer)
    logged = menu.login(individual_customer.account_number, "pwd123")
    assert logged == individual_customer
    menu.logout()
    assert menu.logged_in_customer is None


def test_menu_delete_customer(menu, individual_customer):
    menu.add_customer(individual_customer)
    menu.delete_customer(individual_customer.account_number)
    with pytest.raises(CustomerNotFoundException):
        menu.delete_customer(individual_customer.account_number)


def test_menu_open_account_for_unknown_customer(menu):
    with pytest.raises(CustomerNotFoundException):
        menu.open_account("UNKNOWN", "A200", "current", date.today(), 0.0, 50.0)


def test_menu_initiate_transfer(menu, individual_customer):
    menu.add_customer(individual_customer)
    account1 = menu.open_account(
        customer_id=individual_customer.account_number,
        account_number="A201",
        account_type="current",
        open_date=date.today(),
        initial_balance=100.0,
        rate_or_limit=50.0,
    )
    account2 = menu.open_account(
        customer_id=individual_customer.account_number,
        account_number="A202",
        account_type="savings",
        open_date=date.today(),
        initial_balance=20.0,
        rate_or_limit=1.0,
    )

    tx = menu.initiate_transaction(
        transaction_type="transfer",
        amount=30.0,
        sender_account_number="A201",
        receiver_account_number="A202",
    )

    assert tx.amount == 30.0
    assert account1.running_totals == 70.0
    assert account2.running_totals == 50.0


def test_menu_transaction_unknown_type(menu, individual_customer):
    menu.add_customer(individual_customer)
    menu.open_account(
        customer_id=individual_customer.account_number,
        account_number="A301",
        account_type="current",
        open_date=date.today(),
        initial_balance=100.0,
        rate_or_limit=50.0,
    )
    with pytest.raises(TransactionErrorException):
        menu.initiate_transaction(
            transaction_type="unknown",
            amount=10.0,
            sender_account_number="A301",
            receiver_account_number="A301",
        )
