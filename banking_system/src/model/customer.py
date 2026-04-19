import logging
from typing import List

from src.model.account import Account

logger = logging.getLogger("banking.customer")


class Customer:
    _customer_count = 0

    def __init__(
        self,
        account_number: str,
        name: str,
        address: str,
        contact_number: str,
        email: str,
        password: str,
    ):
        self._account_number = account_number
        self._name = name
        self._address = address
        self._contact_number = contact_number
        self._email = email
        self._password = password
        self._accounts: List[Account] = []
        Customer._customer_count += 1
        logger.info("Created customer %s", account_number)

    @property
    def account_number(self) -> str:
        return self._account_number

    @property
    def name(self) -> str:
        return self._name

    @property
    def address(self) -> str:
        return self._address

    @property
    def contact_number(self) -> str:
        return self._contact_number

    @property
    def email(self) -> str:
        return self._email

    @property
    def password(self) -> str:
        return self._password

    @property
    def accounts(self) -> List[Account]:
        return list(self._accounts)

    def add_account(self, account: Account) -> None:
        self._accounts.append(account)
        logger.info("Customer %s added account %s", self._account_number, account.account_number)

    def remove_account(self, account: Account) -> None:
        if account in self._accounts:
            self._accounts.remove(account)
            logger.info("Customer %s removed account %s", self._account_number, account.account_number)

    def update_details(
        self,
        name: str = None,
        address: str = None,
        contact_number: str = None,
        email: str = None,
        password: str = None,
    ) -> None:
        if name:
            self._name = name
        if address:
            self._address = address
        if contact_number:
            self._contact_number = contact_number
        if email:
            self._email = email
        if password:
            self._password = password
        logger.info("Customer %s updated details", self._account_number)

    @classmethod
    def total_number_of_customers(cls) -> int:
        return cls._customer_count
