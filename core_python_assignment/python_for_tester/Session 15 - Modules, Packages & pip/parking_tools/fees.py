import math

DAILY_CAP = 200


def hours_from_minutes(minutes):
    """Convert minutes parked to billed hours, rounding up every started hour."""
    if minutes <= 0:
        return 0
    return math.ceil(minutes / 60)


def calculate_fee(vehicle_type, hours):
    """Calculate parking fee for two-wheeler or four-wheeler, capped at ₹200/day."""
    if hours <= 0:
        return 0

    normalized = vehicle_type.strip().lower()
    if normalized in ("two-wheeler", "two_wheeler", "2w", "bike", "scooter"):
        base, extra = 10, 5
    elif normalized in ("four-wheeler", "four_wheeler", "4w", "car"):
        base, extra = 30, 15
    else:
        raise ValueError(f"Unsupported vehicle type: {vehicle_type}")

    extra_hours = max(0, hours - 1)
    fee = base + extra_hours * extra
    return min(fee, DAILY_CAP)