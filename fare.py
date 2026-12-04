from dataclasses import dataclass
from decimal import Decimal, ROUND_HALF_UP
from constants import (BAGGAGE_RATE, BASE_FARE, CLASSES, MONEY_QUANTUM,
                       PROMO_CODES, SENIOR_DISCOUNT, TRAINS)

def money(value: Decimal) -> Decimal:
    """Round monetary results to paise using conventional half-up rounding."""
    return value.quantize(MONEY_QUANTUM, rounding=ROUND_HALF_UP)

@dataclass(frozen=True)
class FareBreakdown:
    slab_fare: Decimal
    senior_discount: Decimal
    discounted_fare: Decimal
    train_stage: Decimal
    train_premium: Decimal
    class_stage: Decimal
    class_premium: Decimal
    excess_weight: Decimal
    baggage_fee: Decimal
    surcharge: Decimal
    final_fare: Decimal

def progressive_fare(distance: int) -> Decimal:
    if distance <= 0:
        raise ValueError("Distance must be positive")
    first = min(distance, 100)
    second = min(max(distance - 100, 0), 200)
    remaining = max(distance - 300, 0)
    return money(BASE_FARE + Decimal(first) + Decimal(second) * Decimal("0.80") + Decimal(remaining) * Decimal("0.60"))

def calculate_fare(distance: int, age: int, baggage: Decimal, train: str, travel_class: str) -> FareBreakdown:
    if age < 0 or age > 125:
        raise ValueError("Age must be between 0 and 125")
    baggage = Decimal(str(baggage))
    if not baggage.is_finite() or baggage < 0:
        raise ValueError("Baggage must be a finite non-negative number")
    train_cfg, class_cfg = TRAINS[train], CLASSES[travel_class]
    slab = progressive_fare(distance)
    senior_discount = money(slab * SENIOR_DISCOUNT) if age > 60 else Decimal("0.00")
    discounted = money(slab - senior_discount)
    train_stage = money(discounted * train_cfg.multiplier)
    class_stage = money(train_stage * class_cfg.multiplier)
    excess = max(Decimal("0"), baggage - class_cfg.baggage_allowance)
    baggage_fee = money(excess * BAGGAGE_RATE)
    final = money(class_stage + baggage_fee + train_cfg.surcharge)
    return FareBreakdown(slab, senior_discount, discounted, train_stage,
                         money(train_stage - discounted), class_stage,
                         money(class_stage - train_stage), excess, baggage_fee,
                         money(train_cfg.surcharge), final)

def apply_promo(subtotal: Decimal, code: str):
    subtotal = money(Decimal(subtotal))
    normalized = code.strip().upper()
    if not normalized:
        return Decimal("0.00"), subtotal, None
    promo = PROMO_CODES.get(normalized)
    if promo is None:
        return Decimal("0.00"), subtotal, None
    kind, value = promo
    discount = money(subtotal * value) if kind == "percent" else min(subtotal, value)
    return discount, money(max(Decimal("0"), subtotal - discount)), normalized

