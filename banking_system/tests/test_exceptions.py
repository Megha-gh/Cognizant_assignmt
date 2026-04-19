import pytest

from src.exceptions import (
    AccountNotFoundException,
    CustomerNotFoundException,
    InsufficientFundsException,
    InvalidLoginException,
    TransactionErrorException,
)


def test_exception_imports():
    assert AccountNotFoundException.__name__ == "AccountNotFoundException"
    assert CustomerNotFoundException.__name__ == "CustomerNotFoundException"
    assert InsufficientFundsException.__name__ == "InsufficientFundsException"
    assert InvalidLoginException.__name__ == "InvalidLoginException"
    assert TransactionErrorException.__name__ == "TransactionErrorException"


def test_exception_raise_types():
    with pytest.raises(CustomerNotFoundException):
        raise CustomerNotFoundException("C001")
    with pytest.raises(AccountNotFoundException):
        raise AccountNotFoundException("A001")
    with pytest.raises(InsufficientFundsException):
        raise InsufficientFundsException("A001", 100.0, 50.0)
    with pytest.raises(InvalidLoginException):
        raise InvalidLoginException()
    with pytest.raises(TransactionErrorException):
        raise TransactionErrorException()
