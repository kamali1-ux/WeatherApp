
import os
import requests
import streamlit as st
from pathlib import Path
from dotenv import load_dotenv
from datetime import datetime
import base64

# 1. Page configuration - FIRST Streamlit command
st.set_page_config(
    page_title="Live Weather App",
    page_icon="🌦️",
    layout="centered"
)

# 2. Load API key
BASE_DIR = Path(__file__).resolve().parent
load_dotenv(BASE_DIR / ".env", override=True)

API_KEY = os.getenv("OPENWEATHER_KEY")

# Also support Streamlit Cloud secrets
if not API_KEY:
    try:
        API_KEY = st.secrets["OPENWEATHER_KEY"]
    except Exception:
        API_KEY = None

# 3. API URLs
CURRENT_URL = "https://api.openweathermap.org/data/2.5/weather"
FORECAST_URL = "https://api.openweathermap.org/data/2.5/forecast"

# 4. Optional background image
bg_path = BASE_DIR / "assets" / "weather-bg.jpg"

if bg_path.exists():
    bg_image = base64.b64encode(
        bg_path.read_bytes()
    ).decode()

    st.markdown(
        f"""
        <style>
        .stApp {{
            background-image: url(
                "data:image/jpeg;base64,{bg_image}"
            );
            background-size: cover;
            background-position: center;
            background-attachment: fixed;
        }}
        </style>
        """,
        unsafe_allow_html=True
    )

# 5. Application heading
st.title("🌦️ Live Weather Application")
st.write("Get real-time weather information and 5-day forecasts.")

# 6. City input
city = st.text_input(
    "Enter City Name",
    placeholder="Example: Coimbatore"
)

if st.button("Get Weather", type="primary"):

    if not API_KEY:
        st.error("API key not found. Check your .env file or Streamlit Secrets.")

    elif not city.strip():
        st.warning("Please enter a city name.")

    else:
        try:
            with st.spinner("Fetching weather details..."):

                # Current weather
                current_response = requests.get(
                    CURRENT_URL,
                    params={
                        "q": city.strip(),
                        "appid": API_KEY,
                        "units": "metric"
                    },
                    timeout=10
                )

                current_response.raise_for_status()
                current = current_response.json()

                # 5-day forecast
                forecast_response = requests.get(
                    FORECAST_URL,
                    params={
                        "q": city.strip(),
                        "appid": API_KEY,
                        "units": "metric"
                    },
                    timeout=10
                )

                forecast_response.raise_for_status()
                forecast = forecast_response.json()

            # Current weather display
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

            # Forecast display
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

        except requests.exceptions.HTTPError as e:

            status = e.response.status_code if e.response is not None else None

            if status == 404:
                st.error("City not found. Please enter a valid city.")

            elif status == 401:
                st.error("Invalid API key. Please check your API key.")

            else:
                st.error(f"Weather API error. Status: {status}")

        except requests.exceptions.RequestException:
            st.error("Network error. Please check your internet connection.")

        except Exception as e:
            st.error(f"Something went wrong: {e}")
