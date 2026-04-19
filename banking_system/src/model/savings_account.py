import logging
from datetime import date

from src.model.account import Account

logger = logging.getLogger("banking.account")


class SavingsAccount(Account):
    def __init__(
        self,
        account_number: str,
        owner_id: str,
        open_date: date,
        interest_rate: float,
        running_totals: float = 0.0,
    ):
        super().__init__(account_number, owner_id, open_date, running_totals)
        self._interest_rate = float(interest_rate)
        logger.info("Created savings account %s with interest rate %s", account_number, interest_rate)

    @property
    def interest_rate(self) -> float:
        return self._interest_rate
