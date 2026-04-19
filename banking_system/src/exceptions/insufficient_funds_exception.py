
class InsufficientFundsException(Exception):
    def __init__(self, account_number: str, amount: float, available: float, message: str | None = None):
        self.account_number = account_number
        self.amount = amount
        self.available = available
        self.message = message or (
            f"Insufficient funds for account '{account_number}': requested {amount}, available {available}"
        )
        super().__init__(self.message)
