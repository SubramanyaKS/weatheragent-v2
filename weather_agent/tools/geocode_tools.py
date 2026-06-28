from weather_agent.model.coordinates import Coordinates
from weather_agent.services import geocode_services


def get_coordinates(city_name: str) -> Coordinates:
    """
    Look up the latitude and longitude for a city.

    Use this tool when a user provides a city or place name and
    geographic coordinates are needed for another tool, such as
    retrieving weather information.

    Args:
        city_name: Name of the city (e.g., "Bengaluru", "London").

    Returns:
        Coordinates containing:
        - latitude
        - longitude
        - city
    """
    return geocode_services.get_coordinates(city_name)