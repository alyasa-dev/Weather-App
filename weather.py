from dotenv import load_dotenv
import os
import sys
import requests

load_dotenv()

api_key = os.getenv("API_KEY")

if not api_key:
    print("Missing API Key! Check your .env file.")
    sys.exit()


def get_weather(city):
    url = "https://api.openweathermap.org/data/2.5/weather"
    params = {
        "q"    : city,
        "appid": api_key,
        "units": "metric"
    }
    try:
        response = requests.get(url=url, params=params, timeout=5)
    except requests.ConnectionError:
        print("Error: No internet connection.")
        return None
    except requests.Timeout:
        print("Error: The server timed out.")
        return None

   
    if response.status_code == 401:
        print("Error: Invalid API key. Check your .env file.")
        return None
    elif response.status_code == 404:
        print("City not found. Please check the spelling.")
        return None
    elif response.status_code == 429:
        print("Error: Too many requests. Please wait a moment.")
        return None
    elif response.status_code != 200:
        print(f"An error occurred: {response.status_code}")
        return None

    return response.json()


def display_weather(data):
    if not data:
        return

    name       = data['name']
    country    = data['sys']['country']
    temp       = data['main']['temp']
    feels_like = data['main']['feels_like']   
    desc       = data['weather'][0]['description'] 
    humidity   = data['main']['humidity']
    wind       = data['wind']['speed']

    print(f"\n--- Weather in {name}, {country} ---")
    print(f"Temperature: {temp}°C  (Feels like {feels_like}°C)")
    print(f"Condition:   {desc.capitalize()}")
    print(f"Humidity:    {humidity}%")
    print(f"Wind Speed:  {wind} m/s")


def main():
    while True:
        city = input("\nEnter city name (or 'quit' to exit): ").strip().lower()

        if not city:
            print("Please enter a city name.")
            continue

        if city in ["quit", "exit"]:
            print("Goodbye!")
            break

        data = get_weather(city)
        display_weather(data)


if __name__ == "__main__":
    main()