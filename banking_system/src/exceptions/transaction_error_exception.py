
class TransactionErrorException(Exception):
    def __init__(self, message: str = "Transaction error occurred"):
        self.message = message
        super().__init__(self.message)
