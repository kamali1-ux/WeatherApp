# 🌦️ Weather App with Live OpenWeather API

## 1. Project Description
The Weather App is a Python-based application that displays real-time weather information for different cities using the OpenWeather API.

It provides current weather details and a 5-day weather forecast.

## 2. Features
- Get real-time weather information.
- Display city temperature in Celsius.
- Display feels-like temperature.
- Show humidity percentage.
- Display weather conditions.
- Show wind speed.
- Provide a 5-day weather forecast.
- Support multiple city searches.
- Handle invalid city names and API errors.

## 3. Technologies Used
- Python 3
- OpenWeather API
- Requests Library
- Python-dotenv Library
- JSON

## 4. Project Structure

```text
WeatherApp/
│
├── main.py
├── .env
├── .gitignore
└── README.md
```

## 5. Installation and Setup

### Step 1: Install Required Libraries

```bash
pip install requests python-dotenv
```

### Step 2: Configure API Key

Create a `.env` file in the project folder.

Add your OpenWeather API key:

```text
OPENWEATHER_KEY=your_api_key
```

Replace `your_api_key` with your actual API key.

**Important:** Never upload your `.env` file or expose your API key publicly.

### Step 3: Run the Application

```bash
python main.py
```

Enter a city name to view its current weather and 5-day forecast.

## 6. API Used

OpenWeather Current Weather API:

https://api.openweathermap.org/data/2.5/weather

OpenWeather 5-Day Forecast API:

https://api.openweathermap.org/data/2.5/forecast

## 7. Sample Testing

The application was successfully tested with the following cities:

| City | Temperature |
|---|---:|
| Coimbatore | 23.88°C |
| Delhi | 14.96°C |
| Mumbai | 28.99°C |
| Bengaluru | 20.