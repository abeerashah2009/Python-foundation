from temperature_converter import celsius_to_fahrenheit, fahrenheit_to_celsius


def process_temperature_list(temperatures, conversion_type):
    converted_temps = []

    if conversion_type not in ("c_to_f", "f_to_c"):
        raise ValueError("Unknown conversion type")

    for temp in temperatures:
        try:
            value = float(temp)
            if conversion_type == "c_to_f":
                converted = celsius_to_fahrenheit(value)
                converted_temps.append((value, converted, "C", "F"))
            else:
                converted = fahrenheit_to_celsius(value)
                converted_temps.append((value, converted, "F", "C"))
        except (ValueError, TypeError):
            print(f"Skipping invalid temperature: {temp}")

    return converted_temps


def display_menu():
    print("\n=== TEMPERATURE CONVERTER ===")
    print("1. Celsius to Fahrenheit")
    print("2. Fahrenheit to Celsius")
    print("3. Celsius to Kelvin")
    print("4. Kelvin to Celsius")
    print("5. Batch conversion")
    print("6. Exit")


def main_converter_loop():
    while True:
        display_menu()
        try:
            choice = int(input("Select option: "))
            if choice == 6:
                print("Thank you!")
                break

            if choice == 5:
                values = input("Enter comma-separated temperatures: ").split(",")
                direction = input("Enter c_to_f or f_to_c: ").strip()
                for original, result, source, target in process_temperature_list(values, direction):
                    print(f"{original}°{source} -> {result:.2f}°{target}")
                continue

            if choice not in (1, 2, 3, 4):
                print("Invalid choice")
                continue

            temp = float(input("Enter temperature: "))
            if choice == 1:
                result = temp * 9 / 5 + 32
                print(f"{result:.2f}°F")
            elif choice == 2:
                result = (temp - 32) * 5 / 9
                print(f"{result:.2f}°C")
            elif choice == 3:
                print(f"{temp + 273.15:.2f}K")
            else:
                if temp < 0:
                    print("Temperature below absolute zero")
                else:
                    print(f"{temp - 273.15:.2f}°C")
        except ValueError:
            print("Please enter a valid number")


if __name__ == "__main__":
    main_converter_loop()
