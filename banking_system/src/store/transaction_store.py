import logging
from typing import List

from src.model.transaction import Transaction

logger = logging.getLogger("banking.transaction")


class TransactionStore:
    def __init__(self):
        self._transactions: List[Transaction] = []

    def add_transaction(self, transaction: Transaction) -> None:
        self._transactions.append(transaction)
        logger.info("Transaction recorded for transaction at %s", transaction.time_stamp)

    def list_transactions(self) -> List[Transaction]:
        return list(self._transactions)
