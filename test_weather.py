import os
import requests
from dotenv import load_dotenv

load_dotenv()
API_KEY = os.getenv("WEATHER_API_KEY")
CITY = "London"  # Change this to your city

url = f"http://api.openweathermap.org/data/2.5/weather?q={CITY}&appid={API_KEY}&units=metric"
response = requests.get(url).json()

if response.get("cod") == 200:
    print(f"City: {response['name']}")
    print(f"Temp: {response['main']['temp']}°C")
    print(f"Humidity: {response['main']['humidity']}%")
else:
    print(f"Error: {response.get('message', 'Unknown error')}")