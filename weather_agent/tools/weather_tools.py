from weather_agent.model.weather import WeatherReport
from weather_agent.services import weather_services

def fetch_weather(latitude:float,longitude:float)->WeatherReport:
    """
    Retrieve the current weather using geographic coordinates.

    Use this tool only when latitude and longitude are already available.

    Args:
        latitude: Latitude of the location.
        longitude: Longitude of the location.

    Returns:
        Current weather including temperature, condition,
        wind speed.
    """
    return weather_services.get_weather(latitude=latitude,longitude=longitude)