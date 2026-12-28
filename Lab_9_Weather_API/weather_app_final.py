#!/usr/bin/env python3
import os, re, sys
from datetime import datetime
from pathlib import Path
import requests
from tabulate import tabulate

BASE_URL = "https://api.openweathermap.org/data/2.5/weather"

def load_key():
    p = Path(".env")
    if p.exists():
        for line in p.read_text().splitlines():
            if line.startswith("OPENWEATHER_API_KEY="):
                return line.split("=", 1)[1].strip()
    return os.getenv("OPENWEATHER_API_KEY", "")

def validate_city_name(city):
    return bool(city and re.fullmatch(r"[A-Za-z][A-Za-z -]*(?:,[A-Za-z]{2})?", city.strip()))

def get_weather_data(city, key):
    if not validate_city_name(city):
        print("Invalid city:", city)
        return None
    try:
        r = requests.get(BASE_URL, params={"q": city, "appid": key, "units": "metric"}, timeout=10)
        if r.status_code == 200:
            return r.json()
        if r.status_code == 401:
            print("Invalid API key")
        elif r.status_code == 404:
            print("City not found:", city)
        else:
            print("API error:", r.status_code)
    except requests.exceptions.Timeout:
        print("Request timeout:", city)
    except requests.exceptions.RequestException as e:
        print("Network error:", e)
    except ValueError as e:
        print("JSON error:", e)
    return None

def extract_weather_info(data):
    if not data:
        return None
    try:
        return {
            "City": data["name"],
            "Country": data["sys"]["country"],
            "Temperature (°C)": data["main"]["temp"],
            "Feels Like (°C)": data["main"]["feels_like"],
            "Humidity (%)": data["main"]["humidity"],
            "Pressure (hPa)": data["main"]["pressure"],
            "Weather": data["weather"][0]["description"].title(),
            "Wind Speed (m/s)": data.get("wind", {}).get("speed", "N/A"),
            "Visibility (m)": data.get("visibility", "N/A"),
            "Timestamp": datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        }
    except (KeyError, IndexError, TypeError) as e:
        print("Data extraction error:", e)
        return None

def get_multiple_cities_weather(cities, key):
    results = []
    for city in cities:
        print("Fetching:", city)
        item = extract_weather_info(get_weather_data(city, key))
        if item:
            results.append(item)
    return results

def display_weather_table(items):
    if items:
        print(tabulate([list(x.values()) for x in items], headers=list(items[0]), tablefmt="grid"))
    else:
        print("No weather data to display.")

def display_weather_summary(items):
    if not items:
        return
    t = [x["Temperature (°C)"] for x in items]
    h = [x["Humidity (%)"] for x in items]
    print(tabulate([
        ["Total Cities", len(items)],
        ["Average Temperature °C", f"{sum(t)/len(t):.1f}"],
        ["Highest Temperature °C", max(t)],
        ["Lowest Temperature °C", min(t)],
        ["Average Humidity %", f"{sum(h)/len(h):.1f}"]
    ], headers=["Metric", "Value"], tablefmt="simple"))

def convert_temperature(celsius):
    return {
        "Celsius": f"{celsius:.1f}°C",
        "Fahrenheit": f"{celsius * 9/5 + 32:.1f}°F",
        "Kelvin": f"{celsius + 273.15:.1f}K"
    }

def export_to_file(items, filename="weather_data.txt"):
    try:
        with open(filename, "w", encoding="utf-8") as f:
            f.write("Weather Data Export\n" + "="*50 + "\n")
            f.write(f"Generated: {datetime.now()}\n\n")
            for x in items:
                f.write(f"{x['City']}, {x['Country']}\n")
                f.write(f"Temperature: {x['Temperature (°C)']}°C\n")
                f.write(f"Weather: {x['Weather']}\nHumidity: {x['Humidity (%)']}%\n")
                f.write("-"*30 + "\n")
        print("Exported:", filename)
        return True
    except OSError as e:
        print("Export error:", e)
        return False

def main():
    key = load_key()
    if not key or key == "YOUR_API_KEY_HERE":
        print("Set OPENWEATHER_API_KEY in .env first.")
        return 1
    value = input("Enter cities separated by commas (Enter for defaults): ").strip()
    cities = [x.strip() for x in value.split(",") if x.strip()] if value else ["London", "New York", "Tokyo", "Sydney", "Paris"]
    results = get_multiple_cities_weather(cities, key)
    display_weather_table(results)
    display_weather_summary(results)
    if results:
        export_to_file(results)
    return 0 if results else 1

if __name__ == "__main__":
    sys.exit(main())
