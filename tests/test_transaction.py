from decimal import Decimal

import pytest

from ledger.transaction import Transaction


@pytest.fixture
def transaction() -> Transaction:
    return Transaction(source_id=1, destination_id=2, amount=Decimal("5.02"))


def test_transaction_keeps_its_source_id(transaction: Transaction) -> None:
    assert transaction.source_id == 1


def test_transaction_keeps_its_destination_id(transaction: Transaction) -> None:
    assert transaction.destination_id == 2


def test_transaction_keeps_its_amount(transaction: Transaction) -> None:
    assert transaction.amount == Decimal("5.02")


def test_transaction_rejects_zero_source_id() -> None:
    with pytest.raises(ValueError, match="Source ID can't be zero"):
        Transaction(source_id=0, destination_id=2, amount=Decimal("5.02"))


def test_transaction_rejects_zero_destination_id() -> None:
    with pytest.raises(ValueError, match="Destination ID can't be zero"):
        Transaction(source_id=1, destination_id=0, amount=Decimal("5.02"))


def test_transaction_rejects_negative_source_id() -> None:
    with pytest.raises(ValueError, match="Source ID can't be negative"):
        Transaction(source_id=-1, destination_id=2, amount=Decimal("5.02"))


def test_transaction_rejects_negative_destination_id() -> None:
    with pytest.raises(ValueError, match="Destination ID can't be negative"):
        Transaction(source_id=1, destination_id=-2, amount=Decimal("5.02"))


def test_transaction_rejects_float_source_id() -> None:
    with pytest.raises(ValueError, match="Source ID must be an integer"):
        Transaction(source_id=1.3, destination_id=2, amount=Decimal("5.02"))


def test_transaction_rejects_float_destination_id() -> None:
    with pytest.raises(ValueError, match="Destination ID must be an integer"):
        Transaction(source_id=1, destination_id=2.6, amount=Decimal("5.02"))


def test_transaction_rejects_string_source_id() -> None:
    with pytest.raises(ValueError, match="Source ID must be an integer"):
        Transaction(source_id="1", destination_id=2, amount=Decimal("5.02"))


def test_transaction_rejects_bool_source_id() -> None:
    with pytest.raises(ValueError, match="Source ID must be an integer"):
        Transaction(source_id=True, destination_id=2, amount=Decimal("5.02"))


def test_transaction_rejects_negative_amount() -> None:
    with pytest.raises(ValueError, match="Amount can't be smaller or equal to zero"):
        Transaction(source_id=1, destination_id=2, amount=Decimal("-5"))


def test_transaction_rejects_zero_amount() -> None:
    with pytest.raises(ValueError, match="Amount can't be smaller or equal to zero"):
        Transaction(source_id=1, destination_id=2, amount=Decimal("0"))
