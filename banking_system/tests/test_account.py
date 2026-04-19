from datetime import date

from src.model.account import Account
from src.model.current_account import CurrentAccount
from src.model.savings_account import SavingsAccount


def test_account_creation():
    account = Account("A001", "C001", date.today(), running_totals=150.0)
    assert account.account_number == "A001"
    assert account.owner_id == "C001"
    assert account.running_totals == 150.0


def test_savings_account_inherits_account():
    savings = SavingsAccount("S001", "C001", date.today(), interest_rate=2.5, running_totals=100.0)
    assert savings.account_number == "S001"
    assert savings.interest_rate == 2.5
    assert savings.running_totals == 100.0


def test_current_account_overdraft():
    current = CurrentAccount("C001", "C001", date.today(), overdraft_limit=200.0, running_totals=50.0)
    assert current.account_number == "C001"
    assert current.overdraft_limit == 200.0
    assert current.running_totals == 50.0
