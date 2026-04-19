
class AccountNotFoundException(Exception):
    def __init__(self, account_number: str, message: str | None = None):
        self.account_number = account_number
        self.message = message or f"Account '{account_number}' not found"
        super().__init__(self.message)
