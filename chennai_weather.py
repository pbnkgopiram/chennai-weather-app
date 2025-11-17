import requests
import json
from datetime import datetime
from dotenv import load_dotenv
import os

# Load environment variables from .env file
load_dotenv()

def get_weather_in_chennai():
    # OpenWeatherMap API configuration
    API_KEY = os.getenv("API_KEY")  # Load from .env file
    CITY = "Chennai"
    COUNTRY_CODE = "IN"
    BASE_URL = "http://api.openweathermap.org/data/2.5/weather"
    
    # Create the API URL with parameters
    url = f"{BASE_URL}?q={CITY},{COUNTRY_CODE}&appid={API_KEY}&units=metric"
    
    try:
        # Make the API request
        response = requests.get(url)
        response.raise_for_status()  # Raise an exception for bad status codes
        
        # Parse the JSON response
        weather_data = response.json()
        
        # Extract relevant information
        temperature = weather_data['main']['temp']
        humidity = weather_data['main']['humidity']
        description = weather_data['weather'][0]['description']
        wind_speed = weather_data['wind']['speed']
        
        # Get current time
        current_time = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        
        # Print the weather information
        print(f"\nCurrent Weather in Chennai (as of {current_time}):")
        print("=" * 50)
        print(f"Temperature: {temperature}°C")
        print(f"Humidity: {humidity}%")
        print(f"Conditions: {description.capitalize()}")
        print(f"Wind Speed: {wind_speed} m/s")
        
    except requests.exceptions.RequestException as e:
        print(f"Error fetching weather data: {e}")
    except KeyError as e:
        print(f"Error parsing weather data: {e}")
    except Exception as e:
        print(f"An unexpected error occurred: {e}")

if __name__ == "__main__":
    get_weather_in_chennai()