import requests
import datetime

def fetch_weather_data(lat: float, lon: float) -> dict:
    """Fetches current weather data from Open-Meteo API."""
    url = "https://api.open-meteo.com/v1/forecast"
    params = {
        "latitude": lat,
        "longitude": lon,
        "current_weather": True,
    }
    response = requests.get(url, params=params)
    response.raise_for_status()  # Raises an error for bad status
    return response.json()

def transform_weather_data(raw_data: dict) -> dict:
    """Extracts and transforms current weather info."""
    current = raw_data.get("current_weather", {})
    transformed = {
        "timestamp": datetime.datetime.now().isoformat(),
        "temperature_C": current.get("temperature"),
        "windspeed_kmh": current.get("windspeed"),
        "weather_code": current.get("weathercode"),
        "latitude": raw_data.get("latitude"),
        "longitude": raw_data.get("longitude")
    }
    return transformed

def main():
    # Example coordinates (New York City)
    lat, lon = 40.7128, -74.0060

    print("Fetching weather data...")
    raw_data = fetch_weather_data(lat, lon)
    weather_info = transform_weather_data(raw_data)

    print("\n--- Current Weather Info ---")
    for key, value in weather_info.items():
        print(f"{key}: {value}")

if __name__ == "__main__":
    main()
