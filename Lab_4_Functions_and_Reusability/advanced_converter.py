def convert_from_celsius(celsius):
    try:
        celsius = float(celsius)
        if celsius < -273.15:
            return None, None, None, "Temperature below absolute zero"
        return (
            (celsius * 9 / 5) + 32,
            celsius + 273.15,
            (celsius + 273.15) * 9 / 5,
            "Success"
        )
    except (ValueError, TypeError):
        return None, None, None, "Invalid input"


def universal_temperature_converter(temperature, from_scale, to_scale):
    try:
        temperature = float(temperature)
        from_scale, to_scale = from_scale.upper(), to_scale.upper()

        if from_scale not in ("C", "F", "K") or to_scale not in ("C", "F", "K"):
            return None, "Unsupported temperature scale"

        celsius = {
            "C": temperature,
            "F": (temperature - 32) * 5 / 9,
            "K": temperature - 273.15
        }[from_scale]

        if celsius < -273.15:
            return None, "Temperature below absolute zero"

        result = {
            "C": celsius,
            "F": celsius * 9 / 5 + 32,
            "K": celsius + 273.15
        }[to_scale]

        return result, "Success"
    except (ValueError, TypeError, AttributeError):
        return None, "Invalid temperature value"


if __name__ == "__main__":
    print("Conversions from 100°C:")
    print(convert_from_celsius(100))

    for temp, source, target in [
        (32, "F", "C"), (0, "C", "K"),
        (273.15, "K", "F"), (100, "C", "F")
    ]:
        result, status = universal_temperature_converter(temp, source, target)
        print(f"{temp}°{source} = {result:.2f}°{target}" if status == "Success" else status)
