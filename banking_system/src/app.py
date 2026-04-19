import logging
from datetime import date
from typing import Optional

from src.exceptions.account_not_found_exception import AccountNotFoundException
from src.exceptions.customer_not_found_exception import CustomerNotFoundException
from src.exceptions.invalid_login_exception import InvalidLoginException
from src.exceptions.transaction_error_exception import TransactionErrorException
from src.logging_config import configure_logging
from src.model.current_account import CurrentAccount
from src.model.direct_debit import DirectDebit
from src.model.external_transaction import ExternalTransaction
from src.model.individual import Individual
from src.model.customer import Customer
from src.model.savings_account import SavingsAccount
from src.model.transaction import Transaction
from src.model.corporate import Corporate
from src.store.account_store import AccountStore
from src.store.customer_store import CustomerStore
from src.store.transaction_store import TransactionStore
from src.view.banking_view import BankingView

logger = logging.getLogger("banking.app")


class Menu:
    def __init__(self):
        configure_logging()
        self.logger = logger
        self.customer_store = CustomerStore()
        self.account_store = AccountStore()
        self.transaction_store = TransactionStore()
        self.logged_in_customer: Optional[Customer] = None

    def add_customer(self, customer: Customer) -> None:
        self.customer_store.add_customer(customer)
        logger.info("Added customer %s", customer.account_number)

    def delete_customer(self, customer_id: str) -> None:
        customer = self.customer_store.remove_customer(customer_id)
        if not customer:
            raise CustomerNotFoundException(f"Customer {customer_id} not found")
        for account in customer.accounts:
            self.account_store.remove_account(account.account_number)
        logger.info("Deleted customer %s", customer_id)

    def open_account(
        self,
        customer_id: str,
        account_number: str,
        account_type: str,
        open_date: date,
        initial_balance: float = 0.0,
        rate_or_limit: float = 0.0,
    ):
        customer = self.customer_store.get_customer(customer_id)
        if not customer:
            raise CustomerNotFoundException(f"Customer {customer_id} not found")

        if account_type.lower() == "savings":
            account = SavingsAccount(account_number, customer_id, open_date, interest_rate=rate_or_limit, running_totals=initial_balance)
        elif account_type.lower() == "current":
            account = CurrentAccount(account_number, customer_id, open_date, overdraft_limit=rate_or_limit, running_totals=initial_balance)
        else:
            raise TransactionErrorException(f"Unknown account type: {account_type}")

        customer.add_account(account)
        self.account_store.add_account(account)
        logger.info("Opened %s account %s for customer %s", account_type, account_number, customer_id)
        return account

    def close_account(self, account_number: str) -> None:
        account = self.account_store.get_account(account_number)
        if not account:
            raise AccountNotFoundException(f"Account {account_number} not found")

        owner = self.customer_store.get_customer(account.owner_id)
        if owner:
            owner.remove_account(account)
        self.account_store.remove_account(account_number)
        logger.info("Closed account %s", account_number)

    def edit_customer_details(self, customer_id: str, **kwargs) -> None:
        customer = self.customer_store.get_customer(customer_id)
        if not customer:
            raise CustomerNotFoundException(f"Customer {customer_id} not found")
        customer.update_details(
            name=kwargs.get("name"),
            address=kwargs.get("address"),
            contact_number=kwargs.get("contact_number"),
            email=kwargs.get("email"),
            password=kwargs.get("password"),
        )
        logger.info("Updated details for customer %s", customer_id)

    def login(self, customer_id: str, password: str) -> Customer:
        customer = self.customer_store.get_customer(customer_id)
        if not customer or customer.password != password:
            raise InvalidLoginException("Invalid customer ID or password")
        self.logged_in_customer = customer
        logger.info("Customer %s logged in", customer_id)
        return customer

    def logout(self) -> None:
        if self.logged_in_customer:
            logger.info("Customer %s logged out", self.logged_in_customer.account_number)
        self.logged_in_customer = None

    def initiate_transaction(
        self,
        transaction_type: str,
        amount: float,
        sender_account_number: str,
        receiver_account_number: str,
        **kwargs,
    ) -> Transaction:
        sender = self.account_store.get_account(sender_account_number)
        receiver = self.account_store.get_account(receiver_account_number)
        if not sender:
            raise AccountNotFoundException(f"Sender account {sender_account_number} not found")
        if not receiver:
            raise AccountNotFoundException(f"Receiver account {receiver_account_number} not found")

        if transaction_type.lower() == "direct_debit":
            payment_date = kwargs.get("payment_date")
            transaction = DirectDebit(amount, sender, receiver, payment_date)
        elif transaction_type.lower() == "external_transaction":
            transaction = ExternalTransaction(
                amount,
                sender,
                receiver,
                kwargs.get("branch_name", ""),
                kwargs.get("branch_address", ""),
                kwargs.get("branch_post_code", ""),
                kwargs.get("branch_code", ""),
            )
        elif transaction_type.lower() == "transfer":
            transaction = Transaction(amount, sender, receiver)
        else:
            raise TransactionErrorException(f"Unknown transaction type: {transaction_type}")

        transaction.withdraw_money(sender)
        transaction.deposit_money(receiver)
        self.transaction_store.add_transaction(transaction)
        logger.info(
            "Executed %s transaction %.2f from %s to %s",
            transaction_type,
            amount,
            sender_account_number,
            receiver_account_number,
        )
        return transaction

    def display_summary(self) -> None:
        BankingView.display_customers(self.customer_store.list_customers())
        BankingView.display_accounts(self.account_store.list_accounts())
        BankingView.display_transactions(self.transaction_store.list_transactions())


def main() -> None:
    configure_logging()
    menu = Menu()
    print("Banking application initialized")


if __name__ == "__main__":
    main()
