

from weather_agent.utils.environment import COORDINATE_API_LINK, WEATHER_API_LINK


def construct_coordinates_url(city:str):
    url = f"{COORDINATE_API_LINK}?q={city}"
    return url

def construct_weather_url(longitude,latitude):
    url = f"{WEATHER_API_LINK}?latitude={latitude}&longitude={longitude}&current_weather=true"
    return url