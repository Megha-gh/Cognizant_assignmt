import logging
from datetime import datetime
from typing import Optional

from src.model.transaction import Transaction

logger = logging.getLogger("banking.transaction")


class ExternalTransaction(Transaction):
    def __init__(
        self,
        amount: float,
        sender,
        receiver,
        branch_name: str,
        branch_address: str,
        branch_post_code: str,
        branch_code: str,
        time_stamp: Optional[datetime] = None,
    ):
        super().__init__(amount, sender, receiver, time_stamp)
        self._branch_name = branch_name
        self._branch_address = branch_address
        self._branch_post_code = branch_post_code
        self._branch_code = branch_code
        logger.info(
            "Created external transaction %.2f from %s to %s via branch %s",
            amount,
            sender.account_number if sender else None,
            receiver.account_number if receiver else None,
            branch_name,
        )

    @property
    def branch_name(self) -> str:
        return self._branch_name

    @property
    def branch_address(self) -> str:
        return self._branch_address

    @property
    def branch_post_code(self) -> str:
        return self._branch_post_code

    @property
    def branch_code(self) -> str:
        return self._branch_code
