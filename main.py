
import os
import requests
from dotenv import load_dotenv
from datetime import datetime

# Load API key
load_dotenv()

API_KEY = os.getenv("OPENWEATHER_KEY")

# API URLs
WEATHER_URL = "https://api.openweathermap.org/data/2.5/weather"
FORECAST_URL = "https://api.openweathermap.org/data/2.5/forecast"


# Function to fetch weather data
def fetch_data(url, city):

    params = {
        "q": city,
        "appid": API_KEY,
        "units": "metric"
    }

    try:
        response = requests.get(
            url,
            params=params,
            timeout=10
        )

        if response.status_code == 401:
            print("Invalid API key. Please check your key.")
            return None

        elif response.status_code == 404:
            print("City not found. Please enter a valid city.")
            return None

        elif response.status_code != 200:
            print("API Error:", response.status_code)
            return None

        return response.json()

    except requests.exceptions.RequestException:
        print("Network error! Check your internet connection.")
        return None


# Function to display current weather
def get_weather(city):

    data = fetch_data(WEATHER_URL, city)

    if data is None:
        return False

    print("\n========== CURRENT WEATHER ==========")

    main = data.get("main", {})
    weather = data.get("weather", [{}])[0]
    wind = data.get("wind", {})

    print("City:", data.get("name", city))
    print("Temperature:", main.get("temp", "N/A"), "°C")
    print("Feels Like:", main.get("feels_like", "N/A"), "°C")
    print("Humidity:", main.get("humidity", "N/A"), "%")
    print("Weather:", weather.get("description", "N/A"))
    print("Wind Speed:", wind.get("speed", "N/A"), "m/s")

    return True


# Function to display 5-day forecast
def get_forecast(city):

    data = fetch_data(FORECAST_URL, city)

    if data is None:
        print("Forecast unavailable.")
        return

    print("\n========== 5-DAY WEATHER FORECAST ==========")

    daily_forecast = {}

    for item in data.get("list", []):

        date_time = item.get("dt_txt", "")
        date = date_time.split(" ")[0]
        forecast_time = date_time.split(" ")[1]

        if date not in daily_forecast:
            daily_forecast[date] = item

        if forecast_time == "12:00:00":
            daily_forecast[date] = item

    print("-" * 65)

    print("{:<15} {:<15} {:<25}".format(
        "DATE", "TEMP (°C)", "CONDITION"
    ))

    print("-" * 65)

    for date, item in list(daily_forecast.items())[:5]:

        temp = item.get("main", {}).get("temp", "N/A")

        condition = item.get("weather", [{}])[0].get(
            "description", "N/A"
        )

        formatted_date = datetime.strptime(
            date, "%Y-%m-%d"
        ).strftime("%d-%m-%Y")

        print("{:<15} {:<15} {:<25}".format(
            formatted_date, temp, condition
        ))

    print("-" * 65)


# Main application
def main():

    if not API_KEY:
        print("API key missing!")
        print("Please check your .env file.")
        return

    print("\n========================================")
    print("       LIVE WEATHER APPLICATION")
    print("========================================")

    while True:

        city = input(
            "\nEnter city name (blank to exit): "
        ).strip()

        if not city:
            print("\nThank you for using Weather App!")
            break

        if get_weather(city):
            get_forecast(city)


# Start the application
if __name__ == "__main__":
    main()
