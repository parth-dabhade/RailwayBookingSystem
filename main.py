from decimal import Decimal
from pathlib import Path
from rich.table import Table
from comparison import compare_options
from constants import CLASSES, TRAINS
from invoice import duration_text, generate_invoice, save_invoice
from passenger import Passenger
from reservation import Reservation
from routes import CITIES, ROUTES, all_routes, destinations_from, get_distance
from terminal import ask_valid, console, header, select
from validation import validate_decimal, validate_int, validate_name

def new_reservation(prefill=None):
    console.print("[bold]01 Journey > 02 Passengers > 03 Fare > 04 Confirm[/bold]")
    source = prefill[0] if prefill else select("Departure city", CITIES)
    destination = prefill[1] if prefill else select("Destination city", destinations_from(source))
    distance = get_distance(source, destination)
    for name, cfg in TRAINS.items(): console.print(f"{name}: {duration_text(distance, name)}")
    train = prefill[2] if prefill else select("Train type", TRAINS)
    travel_class = prefill[3] if prefill else select("Travel class", CLASSES)
    count = ask_valid("Number of passengers", lambda v: validate_int(v, 1, 20, "Passenger count"))
    passengers = []
    for i in range(count):
        console.print(f"[green]Passenger {i + 1} of {count}[/green]")
        name = ask_valid("Name", validate_name)
        age = ask_valid("Age", lambda v: validate_int(v, 0, 125, "Age"))
        baggage = ask_valid("Baggage kg", lambda v: validate_decimal(v, Decimal("0"), "Baggage"))
        passengers.append(Passenger(name, age, baggage))
    console.print("[bold]AVAILABLE DISCOUNTS[/bold]\nADG20 - Save 20%\nWINTER500 - Save up to INR 500")
    promo = input("Promo code (Enter to skip): ")
    booking = Reservation(source, destination, train, travel_class, passengers, promo)
    text = generate_invoice(booking)
    console.print(text)
    if select("Save invoice?", ["No", "Yes"]) == "Yes":
        path = Path(f"invoice_{booking.reservation_id}.txt")
        save_invoice(text, str(path)); console.print(f"[green]Saved to {path}[/green]")

def comparison():
    source = select("Departure", CITIES); destination = select("Destination", destinations_from(source))
    age = ask_valid("Passenger age", lambda v: validate_int(v, 0, 125, "Age"))
    baggage = ask_valid("Baggage kg", lambda v: validate_decimal(v, Decimal("0"), "Baggage"))
    distance = get_distance(source, destination); values = compare_options(distance, age, baggage)
    table = Table(title="Journey Cost Comparison"); table.add_column("Train")
    for cls in CLASSES: table.add_column(cls, justify="right")
    table.add_column("Duration")
    lowest = min(values.values())
    for train in TRAINS:
        cells = [f"[green]INR {values[train, cls]}[/green]" if values[train, cls] == lowest else f"INR {values[train, cls]}" for cls in CLASSES]
        table.add_row(train, *cells, duration_text(distance, train))
    console.print(table)
    if select("Continue", ["Return to menu", "Reserve a combination"]) == "Reserve a combination":
        new_reservation((source, destination, select("Train", TRAINS), select("Class", CLASSES)))

def network():
    table = Table(title="Railway Network"); table.add_column("Source"); table.add_column("Destination"); table.add_column("Distance", justify="right")
    for a, b, d in all_routes(): table.add_row(a, b, f"{d} km")
    console.print(table); input("Press Enter to return...")

def rules():
    console.print("Base INR 100; first 100 km @ 1.00, next 200 @ 0.80, remainder @ 0.60.\nAge >60 saves 40%. Premiums, baggage at INR 15/kg excess, then surcharge.\nPromo: ADG20 or WINTER500.")
    input("Press Enter to return...")

def main():
    header()
    while True:
        try:
            choice = select(f"Cities: {len(CITIES)} | Routes: {len(ROUTES)} | Trains: {len(TRAINS)}", ["New Reservation", "Journey Cost Comparison", "Railway Network", "Fare Rules & Discounts", "Exit Terminal"])
            if choice == "New Reservation": new_reservation()
            elif choice == "Journey Cost Comparison": comparison()
            elif choice == "Railway Network": network()
            elif choice == "Fare Rules & Discounts": rules()
            else: console.print("[green]Thank you for using RailEase.[/green]"); return
        except (KeyboardInterrupt, EOFError):
            console.print("\n[yellow]Session cancelled safely.[/yellow]"); return

if __name__ == "__main__": main()

