from dataclasses import dataclass
from decimal import Decimal


def _validate_id(value: object, label: str) -> None:
    if type(value) is not int:
        raise ValueError(f"{label} ID must be an integer")
    if value == 0:
        raise ValueError(f"{label} ID can't be zero")
    if value < 0:
        raise ValueError(f"{label} ID can't be negative")


@dataclass
class Transaction:
    source_id: int
    destination_id: int
    amount: Decimal

    def __post_init__(self) -> None:
        _validate_id(self.source_id, "Source")
        _validate_id(self.destination_id, "Destination")
        if self.amount <= Decimal("0"):
            raise ValueError("Amount can't be smaller or equal to zero")
