import requests
import os
from dotenv import load_dotenv

load_dotenv()

API_KEY = os.getenv("WEATHER_API_KEY")

city = input("Enter name of city: ")

url = f"http://api.weatherapi.com/v1/current.json?key={API_KEY}&q={city},India"

response = requests.get(url)
data = response.json()

if "error" in data:
    print("Error:", data["error"]["message"])
else:
    print("Temperature (°C):", data["current"]["temp_c"])
