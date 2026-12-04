from decimal import Decimal, InvalidOperation

def validate_name(value: str) -> str:
    cleaned = " ".join(value.split())
    if not cleaned:
        raise ValueError("Name cannot be empty")
    return cleaned

def validate_int(value: str, minimum: int, maximum: int, label="Value") -> int:
    try:
        number = int(value)
    except (TypeError, ValueError) as exc:
        raise ValueError(f"{label} must be a whole number") from exc
    if not minimum <= number <= maximum:
        raise ValueError(f"{label} must be between {minimum} and {maximum}")
    return number

def validate_decimal(value: str, minimum=Decimal("0"), label="Value") -> Decimal:
    try:
        number = Decimal(value)
    except (InvalidOperation, TypeError) as exc:
        raise ValueError(f"{label} must be a number") from exc
    if not number.is_finite() or number < minimum:
        raise ValueError(f"{label} must be a finite value of at least {minimum}")
    return number

