def greet_user():
    print("Welcome to the Temperature Converter Lab!")
    print("Let's learn about functions together!")


def celsius_to_fahrenheit(celsius):
    return (float(celsius) * 9 / 5) + 32


def fahrenheit_to_celsius(fahrenheit):
    return (float(fahrenheit) - 32) * 5 / 9


def safe_celsius_to_fahrenheit(celsius):
    try:
        celsius = float(celsius)
        if celsius < -273.15:
            return None, "Temperature below absolute zero"
        return celsius_to_fahrenheit(celsius), "Success"
    except (ValueError, TypeError):
        return None, "Please enter a valid number"


if __name__ == "__main__":
    greet_user()
    print(f"25°C = {celsius_to_fahrenheit(25):.2f}°F")
    print(f"77°F = {fahrenheit_to_celsius(77):.2f}°C")

    for value in [25, "abc", -300, 0]:
        result, message = safe_celsius_to_fahrenheit(value)
        print(f"{value}: {result if result is not None else message}")
