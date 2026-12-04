from dataclasses import dataclass
from decimal import Decimal

@dataclass(frozen=True)
class TrainConfig:
    speed: int
    multiplier: Decimal
    surcharge: Decimal

@dataclass(frozen=True)
class ClassConfig:
    multiplier: Decimal
    baggage_allowance: Decimal

TRAINS = {
    "Superfast": TrainConfig(120, Decimal("1.50"), Decimal("100")),
    "Express": TrainConfig(110, Decimal("1.25"), Decimal("50")),
    "Fast Passenger": TrainConfig(90, Decimal("1.00"), Decimal("0")),
}
CLASSES = {
    "Sleeper": ClassConfig(Decimal("1.00"), Decimal("20")),
    "AC 3-Tier": ClassConfig(Decimal("1.50"), Decimal("30")),
    "AC 2-Tier": ClassConfig(Decimal("2.00"), Decimal("40")),
}
PROMO_CODES = {"ADG20": ("percent", Decimal("0.20")), "WINTER500": ("flat", Decimal("500"))}
BASE_FARE = Decimal("100")
BAGGAGE_RATE = Decimal("15")
SENIOR_DISCOUNT = Decimal("0.40")
MONEY_QUANTUM = Decimal("0.01")

