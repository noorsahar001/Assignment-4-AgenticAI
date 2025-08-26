from decouple import config
import requests
from agents import function_tool

@function_tool
def get_weather(city: str) -> str:
    """
    Fetches weather data for any city.
    Uses WeatherAPI if API key is set, otherwise returns mocked data.
    """
    api_key = config("WEATHER_API_KEY") 
    base_url = "http://api.weatherapi.com/v1/current.json"

    if api_key:   
        try:     #real weather other cities key calling
            response = requests.get(base_url, params={"key": api_key, "q": city})
            data = response.json()

            temp_c = data["current"]["temp_c"]
            condition = data["current"]["condition"]["text"]

            return f"The weather in {city} is {temp_c}°C with {condition}."
        except Exception as e:
            return f"Error fetching weather for {city}: {e}"

    else:   #mocked weather tool calling
        temp_c = 20 + (hash(city) % 10)
        return f"The weather in {city} is {temp_c}°C and sunny (mocked)."
