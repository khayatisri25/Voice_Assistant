import os
import requests
from dotenv import load_dotenv

load_dotenv()


def get_weather(city=None):
    api_key = os.getenv("WEATHER_API_KEY")

    if not api_key:
        return "Weather API key is not configured."

    if not city:
        city = os.getenv("WEATHER_CITY", "Hyderabad")

    url = "https://api.openweathermap.org/data/2.5/weather"

    params = {
        "q": city,
        "appid": api_key,
        "units": "metric"
    }

    try:
        response = requests.get(
            url,
            params=params,
            timeout=10
        )

        print("Weather API status:", response.status_code)

        if response.status_code != 200:
            print("Weather API response:", response.text)

            return (
                f"Weather service returned error "
                f"{response.status_code}."
            )

        data = response.json()

        temperature = data["main"]["temp"]
        feels_like = data["main"]["feels_like"]
        humidity = data["main"]["humidity"]
        description = data["weather"][0]["description"]

        return (
            f"The weather in {city} is {description}. "
            f"The temperature is {temperature:.1f} degrees Celsius, "
            f"feels like {feels_like:.1f} degrees, "
            f"with {humidity} percent humidity."
        )

    except requests.RequestException as error:
        print("Weather connection error:", error)

        return "I am unable to connect to the weather service."