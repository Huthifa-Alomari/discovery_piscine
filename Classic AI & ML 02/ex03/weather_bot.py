#!/usr/bin/env python3
import openmeteo_requests
import niquests

URL = "https://api.open-meteo.com/v1/forecast"
GEO_URL = "https://geocoding-api.open-meteo.com/v1/search"

KEYWORDS = ("weather", "temperature", "humidity", "cloud", "wind")
END_WORDS = ("please", "right now", "now", "today")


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


def is_weather_question(question):
    """Return True if the question has a weather word."""
    text = question.lower()
    return any(word in text for word in KEYWORDS)


def get_city(question):
    """Return the text after the last ' in ', or None."""
    text = question.strip(" ?!.")
    position = text.lower().rfind(" in ")
    if position == -1:
        return None
    city = text[position + 4:]
    for word in END_WORDS:
        if city.lower().endswith(" " + word):
            city = city[:-len(word)].strip(" ,")
    return city.strip(" ,")


def describe_clouds(cloud):
    """Change the cloud number into words."""
    if cloud < 20:
        return "there are no clouds in the sky"
    if cloud < 60:
        return "there are some clouds in the sky"
    return "there are a lot of clouds in the sky"


def answer(question):
    """Return the answer to one question."""
    if not is_weather_question(question):
        return "Sorry, I can only answer questions about the weather."

    city = get_city(question)
    if not city:
        return "Please tell me the city, for example: weather in Paris"

    try:
        location = find_location(city)
        if location is None:
            return f"Sorry, I can't find '{city}'."
        name, latitude, longitude = location
        temperature, humidity, cloud, wind = get_weather(latitude, longitude)
    except Exception:
        return "Could not get the weather. Check your internet."

    return (
        f"The current weather in {name} is a temperature of "
        f"{temperature:.0f} degrees (C), a humidity of {humidity:.0f}%, "
        f"{describe_clouds(cloud)} and a wind of {wind:.0f}km/h."
    )


def main():
    """Ask questions until the user stops."""
    while True:
        question = input("Ask?: ").strip()
        if question.lower() in ("quit", "exit"):
            break
        if question:
            print(answer(question))


if __name__ == "__main__":
    try:
        main()
    except (KeyboardInterrupt, EOFError):
        print("\nBye!")
