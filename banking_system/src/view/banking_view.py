import logging
from typing import List

from src.model.account import Account
from src.model.customer import Customer
from src.model.transaction import Transaction

logger = logging.getLogger("banking.view")


class BankingView:
    @staticmethod
    def display_customers(customers: List[Customer]) -> None:
        logger.info("Displaying %s customers", len(customers))
        print("\n====== Customers ======")
        if not customers:
            print("No customers available")
            return

        for customer in customers:
            print(
                f"Customer ID : {customer.account_number}\n"
                f"Name        : {customer.name}\n"
                f"Email       : {customer.email}\n"
                f"Contact     : {customer.contact_number}\n"
                f"Accounts    : {[account.account_number for account in customer.accounts]}\n"
                "--------------------------"
            )

    @staticmethod
    def display_accounts(accounts: List[Account]) -> None:
        logger.info("Displaying %s accounts", len(accounts))
        print("\n====== Accounts ======")
        if not accounts:
            print("No accounts available")
            return

        for account in accounts:
            print(
                f"Account No  : {account.account_number}\n"
                f"Owner ID    : {account.owner_id}\n"
                f"Balance     : {account.running_totals}\n"
                f"Open Date   : {account.open_date}\n"
                "--------------------------"
            )

    @staticmethod
    def display_transactions(transactions: List[Transaction]) -> None:
        logger.info("Displaying %s transactions", len(transactions))
        print("\n====== Transactions ======")
        if not transactions:
            print("No transactions available")
            return

        for transaction in transactions:
            print(
                f"Amount      : {transaction.amount}\n"
                f"Sender      : {transaction.sender.account_number if transaction.sender else 'N/A'}\n"
                f"Receiver    : {transaction.receiver.account_number if transaction.receiver else 'N/A'}\n"
                f"Timestamp   : {transaction.time_stamp}\n"
                "--------------------------"
            )
