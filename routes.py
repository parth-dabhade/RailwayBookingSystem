ROUTES = {
    frozenset(("New Delhi", "Mumbai")): 1460,
    frozenset(("New Delhi", "Kolkata")): 1525,
    frozenset(("New Delhi", "Chennai")): 2200,
    frozenset(("New Delhi", "Hyderabad")): 1670,
    frozenset(("Mumbai", "Kolkata")): 1970,
    frozenset(("Mumbai", "Chennai")): 1300,
    frozenset(("Mumbai", "Hyderabad")): 711,
    frozenset(("Kolkata", "Chennai")): 1200,
    frozenset(("Kolkata", "Hyderabad")): 1600,
    frozenset(("Chennai", "Hyderabad")): 633,
}
CITIES = tuple(sorted({city for route in ROUTES for city in route}))

def get_distance(source: str, destination: str) -> int:
    if source == destination:
        raise ValueError("Departure and destination must be different")
    try:
        return ROUTES[frozenset((source, destination))]
    except KeyError as exc:
        raise ValueError("Route not found") from exc

def destinations_from(source: str) -> list[str]:
    return sorted(city for city in CITIES if city != source and frozenset((source, city)) in ROUTES)

def all_routes():
    rows = []
    for key, distance in ROUTES.items():
        a, b = sorted(key)
        rows.append((a, b, distance))
    return sorted(rows)

