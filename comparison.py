from decimal import Decimal
from constants import CLASSES, TRAINS
from fare import calculate_fare

def compare_options(distance: int, age: int, baggage: Decimal):
    return {(train, cls): calculate_fare(distance, age, baggage, train, cls).final_fare
            for train in TRAINS for cls in CLASSES}

