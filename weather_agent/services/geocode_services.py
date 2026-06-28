from weather_agent.clients import geocode_client
from weather_agent.model.coordinates import Coordinates


def get_coordinates(city_name):
    return geocode_client.geocode_fetch(city_name)

   