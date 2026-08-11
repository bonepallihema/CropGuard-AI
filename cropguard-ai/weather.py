import requests
import config

DEMO_WEATHER_DATA = {
    "location": "Demo Location (Fallback)",
    "temperature": 27.0,
    "humidity": 78.0,
    "rain_probability": 20.0,
    "wind_speed": 8.0,
    "weather_condition": "Partly Cloudy",
    "forecast_summary": "Mild temperatures and low rain probability expected over the next 24-48 hours.",
    "is_demo_data": True,
    "error_message": None
}

def get_demo_weather(location_name="Demo Location", reason=None):
    data = DEMO_WEATHER_DATA.copy()
    data["location"] = f"{location_name} (Demo Data)" if location_name else "Demo Location"
    if reason:
        data["error_message"] = reason
    return data

def get_weather_data(location_name: str = "Sacramento", use_demo: bool = False) -> dict:
    """
    Fetches real-time weather and 24-48 hour forecast for a location using Open-Meteo API.
    If network fails or use_demo is True, safely returns fallback demo data.
    """
    if use_demo or not location_name or location_name.strip() == "":
        return get_demo_weather(location_name or "Demo Region", reason="Demo weather mode selected.")

    cleaned_location = location_name.strip()

    try:
        # 1. Geocode Location Name -> Lat/Lon
        geo_params = {
            "name": cleaned_location,
            "count": 1,
            "language": "en",
            "format": "json"
        }
        geo_resp = requests.get(config.GEOCODING_API_URL, params=geo_params, timeout=5)
        if geo_resp.status_code != 200:
            return get_demo_weather(cleaned_location, reason="Geocoding service unavailable.")

        geo_data = geo_resp.json()
        results = geo_data.get("results", [])
        if not results:
            return get_demo_weather(cleaned_location, reason=f"Location '{cleaned_location}' not found.")

        first_match = results[0]
        lat = first_match.get("latitude")
        lon = first_match.get("longitude")
        display_name = f"{first_match.get('name', cleaned_location)}, {first_match.get('country', '')}".strip(", ")

        # 2. Fetch Weather Forecast
        weather_params = {
            "latitude": lat,
            "longitude": lon,
            "current": ["temperature_2m", "relative_humidity_2m", "rain", "wind_speed_10m", "weather_code"],
            "hourly": ["precipitation_probability", "temperature_2m", "wind_speed_10m"],
            "timezone": "auto"
        }

        w_resp = requests.get(config.WEATHER_API_URL, params=weather_params, timeout=5)
        if w_resp.status_code != 200:
            return get_demo_weather(display_name, reason="Weather forecast service unavailable.")

        w_data = w_resp.json()
        current = w_data.get("current", {})
        hourly = w_data.get("hourly", {})

        temp = current.get("temperature_2m", 25.0)
        humidity = current.get("relative_humidity_2m", 65.0)
        wind = current.get("wind_speed_10m", 10.0)
        weather_code = current.get("weather_code", 0)

        # Calculate max precipitation probability for next 24h
        precip_probs = hourly.get("precipitation_probability", [15])[:24]
        max_rain_prob = max(precip_probs) if precip_probs else 15.0

        condition_str = interpret_weather_code(weather_code)

        forecast_msg = (
            f"Forecast next 24h: Peak rain probability {max_rain_prob}%, "
            f"wind speeds up to {round(max(hourly.get('wind_speed_10m', [wind])[:24] or [wind]), 1)} km/h."
        )

        return {
            "location": display_name,
            "temperature": round(temp, 1),
            "humidity": round(humidity, 1),
            "rain_probability": round(max_rain_prob, 1),
            "wind_speed": round(wind, 1),
            "weather_condition": condition_str,
            "forecast_summary": forecast_msg,
            "is_demo_data": False,
            "error_message": None
        }

    except Exception as e:
        print(f"[Weather API Notice] Failed to fetch weather for '{cleaned_location}': {e}")
        return get_demo_weather(cleaned_location, reason="Weather network request failed.")

def interpret_weather_code(code: int) -> str:
    """WMO Weather interpretation codes."""
    if code == 0:
        return "Clear Sky"
    elif code in [1, 2, 3]:
        return "Partly Cloudy"
    elif code in [45, 48]:
        return "Foggy"
    elif code in [51, 53, 55, 61, 63, 65]:
        return "Rain / Drizzle"
    elif code in [80, 81, 82]:
        return "Rain Showers"
    elif code in [95, 96, 99]:
        return "Thunderstorm"
    else:
        return "Mild Weather"


if __name__ == "__main__":
    print("Testing weather.py with real API request...")
    res = get_weather_data("Sacramento")
    print(f"Result for Sacramento: {res}")
