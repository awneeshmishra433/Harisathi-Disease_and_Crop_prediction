import os

# OpenWeatherMap API key (used by weather_fetch() in app.py for Crop Recommendation).
# Website: https://openweathermap.org/
# Get/manage key: https://home.openweathermap.org/api_keys
weather_api_key = os.environ.get("WEATHER_API_KEY", "").strip()
