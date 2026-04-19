
class InvalidLoginException(Exception):
    def __init__(self, message: str = "Invalid customer ID or password"):
        self.message = message
        super().__init__(self.message)
