
import os
import requests
import streamlit as st
from dotenv import load_dotenv
from datetime import datetime

load_dotenv()

API_KEY = os.getenv("OPENWEATHER_KEY")

CURRENT_URL = "https://api.openweathermap.org/data/2.5/weather"
FORECAST_URL = "https://api.openweathermap.org/data/2.5/forecast"

st.set_page_config(
    page_title="Live Weather App",
    page_icon="🌦️",
    layout="centered"
)

st.title("🌦️ Live Weather Application")
st.write("Get real-time weather information and 5-day forecasts.")

city = st.text_input("Enter City Name", placeholder="Example: Coimbatore")

if st.button("Get Weather", type="primary"):
    if not API_KEY:
        st.error("API key not found. Please check your .env file.")

    elif not city.strip():
        st.warning("Please enter a city name.")

    else:
        try:
            with st.spinner("Fetching weather details..."):

                current_response = requests.get(
                    CURRENT_URL,
                    params={
                        "q": city,
                        "appid": API_KEY,
                        "units": "metric"
                    },
                    timeout=10
                )

                current_response.raise_for_status()
                current = current_response.json()

                forecast_response = requests.get(
                    FORECAST_URL,
                    params={
                        "q": city,
                        "appid": API_KEY,
                        "units": "metric"
                    },
                    timeout=10
                )

                forecast_response.raise_for_status()
                forecast = forecast_response.json()

            st.success(f"Weather details for {current['name']}")

            st.subheader("🌡️ Current Weather")

            col1, col2 = st.columns(2)

            col1.metric(
                "Temperature",
                f"{current['main']['temp']} °C"
            )

            col2.metric(
                "Feels Like",
                f"{current['main']['feels_like']} °C"
            )

            col3, col4 = st.columns(2)

            col3.metric(
                "Humidity",
                f"{current['main']['humidity']}%"
            )

            col4.metric(
                "Wind Speed",
                f"{current['wind']['speed']} m/s"
            )

            st.write(
                "**Weather Condition:**",
                current["weather"][0]["description"].title()
            )

            st.divider()
            st.subheader("📅 5-Day Weather Forecast")

            daily_forecast = {}

            for item in forecast["list"]:
                date = item["dt_txt"].split(" ")[0]

                if date not in daily_forecast:
                    daily_forecast[date] = item

                if "12:00:00" in item["dt_txt"]:
                    daily_forecast[date] = item

            for date, item in list(daily_forecast.items())[:5]:
                formatted_date = datetime.strptime(
                    date, "%Y-%m-%d"
                ).strftime("%d-%m-%Y")

                st.write(
                    f"**{formatted_date}** — "
                    f"{item['main']['temp']} °C — "
                    f"{item['weather'][0]['description'].title()}"
                )

        except requests.exceptions.HTTPError:
            if current_response.status_code == 404:
                st.error("City not found. Please enter a valid city.")
            elif current_response.status_code == 401:
                st.error("Invalid API key. Please check your API key.")
            else:
                st.error("Unable to fetch weather information.")

        except requests.exceptions.RequestException:
            st.error("Network error. Please check your internet connection.")

        except Exception as e:
            st.error(f"Something went wrong: {e}")
