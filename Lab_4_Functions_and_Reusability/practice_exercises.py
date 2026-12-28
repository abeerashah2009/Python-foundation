"""Practice exercises for temperature statistics and safe-range validation."""


def temperature_statistics(temperatures):
    """Return minimum, maximum, average and count for valid temperatures."""
    values = [float(value) for value in temperatures]
    if not values:
        raise ValueError("At least one temperature is required")

    return {
        "minimum": min(values),
        "maximum": max(values),
        "average": sum(values) / len(values),
        "count": len(values),
    }


def validate_temperature_range(temperature, minimum, maximum):
    """Validate a numeric temperature against an inclusive safe range."""
    try:
        value = float(temperature)
        lower = float(minimum)
        upper = float(maximum)
    except (ValueError, TypeError):
        return False, "Temperature and range must be numeric"

    if lower > upper:
        return False, "Minimum cannot exceed maximum"
    if value < lower or value > upper:
        return False, "Temperature is outside the safe range"

    return True, "Temperature is within the safe range"


if __name__ == "__main__":
    readings = [18, 22.5, 25, 20]
    print("Temperature statistics:", temperature_statistics(readings))
    print("Safe range:", validate_temperature_range(22, 0, 40))
    print("Unsafe range:", validate_temperature_range(55, 0, 40))
