import pytest
from datetime import date

from src.exceptions.insufficient_funds_exception import InsufficientFundsException
from src.model.account import Account
from src.model.current_account import CurrentAccount
from src.model.transaction import Transaction
from src.model.direct_debit import DirectDebit
from src.model.external_transaction import ExternalTransaction


def test_deposit_withdraw():
    sender = CurrentAccount("A001", "C001", date.today(), overdraft_limit=100.0, running_totals=50.0)
    receiver = Account("A002", "C002", date.today(), running_totals=20.0)
    tx = Transaction(30.0, sender, receiver)

    tx.withdraw_money(sender)
    assert sender.running_totals == 20.0

    tx.deposit_money(receiver)
    assert receiver.running_totals == 50.0


def test_insufficient_funds_raises():
    account = Account("A003", "C003", date.today(), running_totals=10.0)
    tx = Transaction(50.0, account, account)
    with pytest.raises(InsufficientFundsException):
        tx.withdraw_money(account)


def test_direct_debit_has_payment_date():
    sender = Account("A004", "C004", date.today(), running_totals=200.0)
    receiver = Account("A005", "C005", date.today(), running_totals=0.0)
    dd = DirectDebit(20.0, sender, receiver, payment_date=date(2026, 12, 31))

    assert dd.payment_date == date(2026, 12, 31)


def test_external_transaction_branch_data():
    sender = Account("A006", "C006", date.today(), running_totals=200.0)
    receiver = Account("A007", "C007", date.today(), running_totals=0.0)
    ext = ExternalTransaction(
        10.0,
        sender,
        receiver,
        branch_name="City Branch",
        branch_address="101 Bank St",
        branch_post_code="12345",
        branch_code="CB01",
    )

    assert ext.branch_name == "City Branch"
    assert ext.branch_code == "CB01"
