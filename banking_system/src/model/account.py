import logging
from datetime import date
from typing import TYPE_CHECKING, List

if TYPE_CHECKING:
    from src.model.transaction import Transaction

logger = logging.getLogger("banking.account")


class Account:
    def __init__(self, account_number: str, owner_id: str, open_date: date, running_totals: float = 0.0):
        self._account_number = account_number
        self._owner_id = owner_id
        self._open_date = open_date
        self._running_totals = float(running_totals)
        self._transactions: List[Transaction] = []
        logger.info("Created account %s for owner %s", account_number, owner_id)

    @property
    def account_number(self) -> str:
        return self._account_number

    @property
    def owner_id(self) -> str:
        return self._owner_id

    @property
    def open_date(self) -> date:
        return self._open_date

    @property
    def running_totals(self) -> float:
        return self._running_totals

    @running_totals.setter
    def running_totals(self, value: float) -> None:
        self._running_totals = float(value)

    @property
    def transactions(self) -> List["Transaction"]:
        return list(self._transactions)

    def add_transaction(self, transaction: "Transaction") -> None:
        self._transactions.append(transaction)
        logger.info("Account %s recorded transaction amount %.2f", self._account_number, transaction.amount)

    def show_customer_transactions(self) -> List["Transaction"]:
        return self.transactions
