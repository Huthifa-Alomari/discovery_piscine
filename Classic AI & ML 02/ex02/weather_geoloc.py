#!/usr/bin/env python3
import sys

import openmeteo_requests
import niquests

URL = "https://api.open-meteo.com/v1/forecast"
GEO_URL = "https://geocoding-api.open-meteo.com/v1/search"


def find_location(name):
    """Return (name, latitude, longitude), or None if it is not found."""
    response = niquests.get(
        GEO_URL, params={"name": name, "count": 1}, timeout=10
    )
    response.raise_for_status()
    results = response.json().get("results")

    if not results:
        return None

    place = results[0]
    return place["name"], place["latitude"], place["longitude"]


def get_weather(latitude, longitude):
    """Get temperature, humidity, cloud and wind from the API."""
    params = {
        "latitude": latitude,
        "longitude": longitude,
        "current": [
            "temperature_2m",
            "relative_humidity_2m",
            "cloud_cover",
            "wind_speed_10m",
        ],
    }
    client = openmeteo_requests.Client()
    current = client.weather_api(URL, params=params)[0].Current()
    return [current.Variables(i).Value() for i in range(4)]


def main():
    """Ask for a city and show its weather."""
    name = input("Location?: ").strip()

    if not name:
        print("[ERROR] Location cannot be empty.", file=sys.stderr)
        sys.exit(1)

    try:
        location = find_location(name)
        if location is None:
            print(f"[ERROR] '{name}' not found.", file=sys.stderr)
            sys.exit(1)

        city, latitude, longitude = location
        temperature, humidity, cloud, wind = get_weather(latitude, longitude)
    except Exception:
        print(
            "[ERROR] Could not get the weather. Check your internet.",
            file=sys.stderr,
        )
        sys.exit(1)

    print(f"The current weather in {city} is:")
    print(f"- temperature(C): {temperature:.0f}")
    print(f"- humidity: {humidity:.0f}%")
    print(f"- cloud: {cloud:.0f}%")
    print(f"- wind: {wind:.0f}km/h")


if __name__ == "__main__":
    try:
        main()
    except (KeyboardInterrupt, EOFError):
        print("\nBye!")

