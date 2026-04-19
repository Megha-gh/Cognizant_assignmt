import logging
from typing import Dict, List, Optional

from src.model.account import Account

logger = logging.getLogger("banking.account")


class AccountStore:
    def __init__(self):
        self._accounts: Dict[str, Account] = {}

    def add_account(self, account: Account) -> None:
        self._accounts[account.account_number] = account
        logger.info("Account %s added to store", account.account_number)

    def get_account(self, account_number: str) -> Optional[Account]:
        return self._accounts.get(account_number)

    def remove_account(self, account_number: str) -> Optional[Account]:
        account = self._accounts.pop(account_number, None)
        if account:
            logger.info("Account %s removed from store", account_number)
        return account

    def list_accounts(self) -> List[Account]:
        return list(self._accounts.values())

    def list_accounts_by_owner(self, owner_id: str) -> List[Account]:
        return [account for account in self._accounts.values() if account.owner_id == owner_id]
