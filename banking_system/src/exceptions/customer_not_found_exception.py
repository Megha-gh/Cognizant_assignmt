
class CustomerNotFoundException(Exception):
    def __init__(self, customer_id: str, message: str | None = None):
        self.customer_id = customer_id
        self.message = message or f"Customer '{customer_id}' not found"
        super().__init__(self.message)
