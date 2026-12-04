from dataclasses import dataclass, field
from decimal import Decimal
from uuid import uuid4
from fare import FareBreakdown, apply_promo, calculate_fare, money
from passenger import Passenger
from routes import get_distance

@dataclass
class Reservation:
    source: str
    destination: str
    train: str
    travel_class: str
    passengers: list[Passenger]
    promo_code: str = ""
    reservation_id: str = field(default_factory=lambda: f"RE-{uuid4().hex[:6].upper()}")

    def calculate(self):
        distance = get_distance(self.source, self.destination)
        fares = [calculate_fare(distance, p.age, p.baggage, self.train, self.travel_class) for p in self.passengers]
        subtotal = money(sum((f.final_fare for f in fares), Decimal("0")))
        discount, total, applied = apply_promo(subtotal, self.promo_code)
        return fares, subtotal, discount, total, applied

