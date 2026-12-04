from constants import TRAINS

def duration_text(distance: int, train: str) -> str:
    total_minutes = round(distance / TRAINS[train].speed * 60)
    hours, minutes = divmod(total_minutes, 60)
    return f"{hours}h {minutes:02d}m"

def generate_invoice(reservation) -> str:
    from routes import get_distance
    fares, subtotal, discount, total, applied = reservation.calculate()
    distance = get_distance(reservation.source, reservation.destination)
    lines = ["=" * 56, "RAILEASE".center(56), "RESERVATION INVOICE".center(56), "=" * 56,
             f"Reservation ID: {reservation.reservation_id}", "Status: Confirmed (Simulation)", "",
             "JOURNEY", f"{reservation.source} -> {reservation.destination}",
             f"Train: {reservation.train}", f"Class: {reservation.travel_class}",
             f"Distance: {distance} km", f"Duration: {duration_text(distance, reservation.train)}", "",
             "PASSENGER BREAKDOWN", "-" * 56]
    for index, (p, f) in enumerate(zip(reservation.passengers, fares), 1):
        lines += [f"P{index:02d} {p.name} | Age {p.age} | {p.baggage} kg | INR {f.final_fare}",
                  f"  Slab {f.slab_fare}; senior discount -{f.senior_discount}; train premium +{f.train_premium}; class premium +{f.class_premium}; baggage +{f.baggage_fee}; surcharge +{f.surcharge}"]
    lines += ["", "PAYMENT DETAILS", "-" * 56, f"Booking subtotal: INR {subtotal}",
              f"Promotional discount ({applied or 'None'}): - INR {discount}",
              f"TOTAL PAYABLE: INR {total}", "=" * 56, "Thank you for using RailEase!".center(56), "=" * 56]
    return "\n".join(lines)

def save_invoice(text: str, path: str) -> None:
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(text)

