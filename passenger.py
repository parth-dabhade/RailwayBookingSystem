from dataclasses import dataclass
from decimal import Decimal

@dataclass(frozen=True)
class Passenger:
    name: str
    age: int
    baggage: Decimal

    @property
    def category(self) -> str:
        return "Senior" if self.age > 60 else "Regular"

