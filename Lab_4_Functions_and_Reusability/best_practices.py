from datetime import datetime
from pathlib import Path
import time

from temperature_converter import celsius_to_fahrenheit


def log_conversion(original, source, converted, target, log_file):
    try:
        with open(log_file, "a", encoding="utf-8") as file:
            timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
            file.write(f"{timestamp} - {original}°{source} -> {converted}°{target}\n")
    except OSError as error:
        print(f"Logging error: {error}")


def temperature_converter_with_logging(temperature, from_scale, to_scale, log_file=None):
    try:
        temperature = float(temperature)
        from_scale, to_scale = from_scale.upper().strip(), to_scale.upper().strip()

        if from_scale not in ("C", "F", "K") or to_scale not in ("C", "F", "K"):
            return None, False, "Invalid scale. Use C, F or K"

        celsius = {
            "C": temperature,
            "F": (temperature - 32) * 5 / 9,
            "K": temperature - 273.15
        }[from_scale]

        if celsius < -273.15:
            return None, False, "Temperature below absolute zero"

        result = {
            "C": celsius,
            "F": celsius * 9 / 5 + 32,
            "K": celsius + 273.15
        }[to_scale]

        result = round(result, 2)
        if log_file:
            log_conversion(temperature, from_scale, result, to_scale, log_file)

        return result, True, "Conversion successful"
    except (ValueError, TypeError, AttributeError):
        return None, False, "Invalid temperature value"


def benchmark_conversion_methods():
    temperatures = list(range(-50, 151))

    start = time.perf_counter()
    direct = [(temp * 9 / 5) + 32 for temp in temperatures]
    print(f"Direct calculation: {time.perf_counter() - start:.6f}s")

    start = time.perf_counter()
    functions = [celsius_to_fahrenheit(temp) for temp in temperatures]
    print(f"Function calls: {time.perf_counter() - start:.6f}s")

    print(f"Processed {len(direct)} and {len(functions)} temperatures")


if __name__ == "__main__":
    for case in [(25, "C", "F"), (32, "F", "C"),
                 (273.15, "K", "C"), (-300, "C", "F"), ("abc", "C", "F")]:
        print(case, temperature_converter_with_logging(*case, log_file="conversion_log.txt"))

    benchmark_conversion_methods()
