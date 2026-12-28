#!/usr/bin/env python3
import sys

import openmeteo_requests

URL = "https://api.open-meteo.com/v1/forecast"


def ask_number(question, low, high):
    """Ask for one number between low and high."""
    try:
        number = float(input(question))
    except ValueError:
        print("[ERROR] Please enter a number", file=sys.stderr)
        sys.exit(1)

    if not low <= number <= high:
        print(f"[ERROR] The number must be between {low} and {high}",
              file=sys.stderr)
        sys.exit(1)

    return number


def get_weather(latitude, longitude):
    """Get temperature, humidity, cloud and wind from the API."""
    params = {
        "latitude": latitude,
        "longitude": longitude,
        "current": ["temperature_2m", "relative_humidity_2m",
                    "cloud_cover", "wind_speed_10m"],
    }
    client = openmeteo_requests.Client()
    current = client.weather_api(URL, params=params)[0].Current()
    # the order is the same as in the "current" list
    return [current.Variables(i).Value() for i in range(4)]


def main():
    """Ask for a location and show its weather."""
    latitude = ask_number("Latitude?: ", -90, 90)
    longitude = ask_number("Longitude?: ", -180, 180)

    try:
        temperature, humidity, cloud, wind = get_weather(latitude, longitude)
    except Exception:
        print("[ERROR] Could not get the weather. Check your internet.",
              file=sys.stderr)
        sys.exit(1)

    print("The current weather for this location is:")
    print(f"- temperature(C): {temperature:.0f}")
    print(f"- humidity: {humidity:.0f}%")
    print(f"- cloud: {cloud:.0f}%")
    print(f"- wind: {wind:.0f}km/h")


if __name__ == "__main__":
    try:
        main()
    except (KeyboardInterrupt, EOFError):
        print("\nBye!")
