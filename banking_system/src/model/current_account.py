import logging
from datetime import date

from src.model.account import Account

logger = logging.getLogger("banking.account")


class CurrentAccount(Account):
    def __init__(
        self,
        account_number: str,
        owner_id: str,
        open_date: date,
        overdraft_limit: float,
        running_totals: float = 0.0,
    ):
        super().__init__(account_number, owner_id, open_date, running_totals)
        self._overdraft_limit = float(overdraft_limit)
        logger.info("Created current account %s with overdraft limit %s", account_number, overdraft_limit)

    @property
    def overdraft_limit(self) -> float:
        return self._overdraft_limit
