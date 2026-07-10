import os
from datetime import datetime

import requests
from dotenv import load_dotenv
from pymongo import MongoClient

# Load environment variables
load_dotenv()

API_KEY = os.getenv("API_KEY")
MONGO_URI = os.getenv("MONGO_URI")

# Take city from user
CITY = input("Enter city name: ")

# OpenWeather API URL
url = (
    f"https://api.openweathermap.org/data/2.5/weather"
    f"?q={CITY},IN&appid={API_KEY}&units=metric"
)

print("\nFetching weather data...")

# Send request
response = requests.get(url)

# Check API response
if response.status_code != 200:
    print("Error while fetching weather data!")
    print(response.json())
    exit()

# Convert response to dictionary
data = response.json()

# Extract required data
temperature = data["main"]["temp"]
humidity = data["main"]["humidity"]
weather = data["weather"][0]["description"]

# Display weather
print("\n========== WEATHER REPORT ==========")
print(f"City        : {CITY}")
print(f"Temperature : {temperature} °C")
print(f"Humidity    : {humidity}%")
print(f"Condition   : {weather}")
print("===================================")

# Connect to MongoDB
print("\nConnecting to MongoDB...")

client = MongoClient(MONGO_URI)

db = client["weatherDB"]
collection = db["weatherData"]

# Create document
weather_document = {
    "city": CITY,
    "temperature": temperature,
    "humidity": humidity,
    "condition": weather,
    "timestamp": datetime.now()
}

# Insert document
collection.insert_one(weather_document)

print("Weather data inserted successfully!")