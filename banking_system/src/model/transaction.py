import logging
from datetime import datetime
from typing import Optional

from src.exceptions.insufficient_funds_exception import InsufficientFundsException
from src.model.account import Account

logger = logging.getLogger("banking.transaction")


class Transaction:
    def __init__(
        self,
        amount: float,
        sender: Account,
        receiver: Account,
        time_stamp: Optional[datetime] = None,
    ):
        self._amount = float(amount)
        self._sender = sender
        self._receiver = receiver
        self._time_stamp = time_stamp or datetime.now()
        logger.info(
            "Created transaction %.2f from %s to %s",
            self._amount,
            sender.account_number if sender else None,
            receiver.account_number if receiver else None,
        )

    @property
    def amount(self) -> float:
        return self._amount

    @property
    def sender(self) -> Account:
        return self._sender

    @property
    def receiver(self) -> Account:
        return self._receiver

    @property
    def time_stamp(self) -> datetime:
        return self._time_stamp

    def deposit_money(self, account: Account) -> None:
        if self._amount <= 0:
            raise ValueError("Deposit amount must be positive")

        account.running_totals += self._amount
        account.add_transaction(self)
        logger.info("Deposited %.2f to account %s", self._amount, account.account_number)

    def withdraw_money(self, account: Account) -> None:
        if self._amount <= 0:
            raise ValueError("Withdraw amount must be positive")

        available_balance = account.running_totals
        if hasattr(account, "overdraft_limit"):
            available_balance += account.overdraft_limit

        if available_balance < self._amount:
            logger.warning("Insufficient funds for account %s", account.account_number)
            raise InsufficientFundsException(account.account_number, self._amount, available_balance)

        account.running_totals -= self._amount
        account.add_transaction(self)
        logger.info("Withdrew %.2f from account %s", self._amount, account.account_number)
