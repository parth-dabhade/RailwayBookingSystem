# RailEase

**Simpler Journeys. Smarter Reservations.** RailEase is a modular, terminal-only railway reservation simulation for five major Indian cities. It provides validated passenger intake, precise `Decimal` fare calculations, cost comparison, invoices, and cross-platform styled interaction.

## Features

- Ten bidirectional routes stored once with dynamic destination choices
- Three train types and three travel classes
- Exact six-step, per-passenger fare calculation with half-up paise rounding
- Senior citizen, baggage, surcharge, and promotional discount rules
- Nine-option journey comparison, network explorer, plain-text invoices
- Arrow-key menus with numbered fallback, `NO_COLOR` support, graceful cancellation
- Automated unit tests covering routes, boundaries, reference fare, reservations, comparison, validation, and invoices

## Install and run

```bash
python -m pip install -r requirements.txt
python main.py
```

Python 3.10 or newer is required. Set `NO_COLOR=1` to disable colour.

## Architecture

```mermaid
flowchart LR
    main[main.py] --> terminal[terminal.py]
    main --> reservation[reservation.py]
    reservation --> fare[fare.py]
    reservation --> routes[routes.py]
    main --> comparison[comparison.py]
    comparison --> fare
    main --> invoice[invoice.py]
    fare --> constants[constants.py]
    reservation --> passenger[passenger.py]
```

`main.py` coordinates screens; `routes.py` owns network data; `constants.py` owns configuration; `fare.py` owns calculations; `passenger.py` defines passenger data; `reservation.py` coordinates bookings; `validation.py` validates reusable inputs; `terminal.py` owns prompts and styling; `invoice.py` renders invoices; and `comparison.py` reuses the fare engine for all nine combinations.

## Railway network

Routes connect New Delhi, Mumbai, Kolkata, Chennai, and Hyderabad at the assignment-specified distances. Use the Network Explorer for the complete live table.

## Fare method

Each passenger starts at INR 100. Distance slabs add INR 1.00/km for the first 100 km, INR 0.80/km for the next 200, and INR 0.60/km thereafter. Age above 60 receives 40% off this stage. Train then class multipliers apply, followed by INR 15 per excess baggage kg and the train surcharge. Monetary stages use `Decimal` and round half-up to INR 0.01. ADG20 removes 20%; WINTER500 removes up to INR 500 without making the total negative.

## Sample output

```text
RAILEASE — RESERVATION INVOICE
Mumbai -> Hyderabad
Train: Superfast | Class: AC 3-Tier | Duration: 5h 56m
TOTAL PAYABLE: INR 478.91
```

## Tests

```bash
python -m unittest discover -s tests -v
```

## Design assumptions and limitations

This is a local educational simulation: it has no database, authentication, payment processing, seat inventory, or real railway API. Reservation IDs are local references, not official PNRs. Invoice files are optional and excluded from the submission archive.
