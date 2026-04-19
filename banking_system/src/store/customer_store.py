import logging
from typing import Dict, List, Optional

from src.model.customer import Customer

logger = logging.getLogger("banking.customer")


class CustomerStore:
    def __init__(self):
        self._customers: Dict[str, Customer] = {}

    def add_customer(self, customer: Customer) -> None:
        self._customers[customer.account_number] = customer
        logger.info("Customer %s added to store", customer.account_number)

    def get_customer(self, account_number: str) -> Optional[Customer]:
        return self._customers.get(account_number)

    def remove_customer(self, account_number: str) -> Optional[Customer]:
        customer = self._customers.pop(account_number, None)
        if customer:
            logger.info("Customer %s removed from store", account_number)
        return customer

    def list_customers(self) -> List[Customer]:
        return list(self._customers.values())
