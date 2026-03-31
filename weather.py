import requests
import os
from dotenv import load_dotenv

load_dotenv()

API_KEY = os.getenv("API_KEY")

BASE_URL = "http://api.openweathermap.org/data/2.5/weather"

def get_weather(city):
    if not API_KEY:
        print("Error: API key not found.")
        return

    params = {
        "q": city,
        "appid": API_KEY,
        "units": "metric"
    }

    try:
        response = requests.get(BASE_URL, params=params)

        if response.status_code == 429:
            print("Too many requests. Try again later.")
            return

        elif response.status_code != 200:
            print("API error:", response.status_code)
            return

        data = response.json()

        temp = data["main"]["temp"]
        weather = data["weather"][0]["description"]

        # Not logging city → protects user privacy (GDPR data minimization)

        print(f"Temperature: {temp}°C")
        print(f"Weather: {weather}")

    except Exception as e:
        print("Error:", e)


city = input("Enter city: ")
get_weather(city)