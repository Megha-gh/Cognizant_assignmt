from src.model.customer import Customer


class Corporate(Customer):
    def __init__(
        self,
        account_number: str,
        name: str,
        address: str,
        contact_number: str,
        email: str,
        password: str,
        company_type: str,
    ):
        super().__init__(account_number, name, address, contact_number, email, password)
        self._company_type = company_type

    @property
    def company_type(self) -> str:
        return self._company_type
