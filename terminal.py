import os
from decimal import Decimal
from rich.console import Console
from rich.panel import Panel
from rich.table import Table
from InquirerPy import inquirer
from constants import CLASSES, TRAINS
from validation import validate_decimal, validate_int, validate_name

console = Console(no_color=os.getenv("NO_COLOR") is not None)

def select(message, choices):
    try:
        return inquirer.select(message=message, choices=list(choices), qmark="").execute()
    except Exception:
        while True:
            console.print(message)
            for i, choice in enumerate(choices, 1): console.print(f"  {i}. {choice}")
            try: return list(choices)[validate_int(input("> "), 1, len(choices), "Selection") - 1]
            except ValueError as exc: console.print(f"[red]{exc}[/red]")

def ask_valid(message, validator):
    while True:
        try: return validator(input(f"{message}: "))
        except ValueError as exc: console.print(f"[red]{exc}[/red]")

def header():
    console.print(Panel("[bold green]RAILEASE[/bold green]\nRailway Reservation Terminal\n[grey62]Simpler Journeys. Smarter Reservations.[/grey62]", expand=False))

