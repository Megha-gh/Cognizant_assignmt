import logging
from datetime import date
from typing import Optional

from src.model.transaction import Transaction

logger = logging.getLogger("banking.transaction")


class DirectDebit(Transaction):
    def __init__(
        self,
        amount: float,
        sender,
        receiver,
        payment_date: Optional[date] = None,
        time_stamp=None,
    ):
        super().__init__(amount, sender, receiver, time_stamp)
        self._payment_date = payment_date
        logger.info(
            "Created direct debit transaction %.2f from %s to %s on %s",
            amount,
            sender.account_number if sender else None,
            receiver.account_number if receiver else None,
            payment_date,
        )

    @property
    def payment_date(self) -> Optional[date]:
        return self._payment_date
