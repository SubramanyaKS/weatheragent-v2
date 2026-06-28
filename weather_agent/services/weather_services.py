from weather_agent.clients import weather_client
from weather_agent.model.weather import WeatherReport


def get_weather(latitude:float,longitude:float):
    return weather_client.weather_fetch(latitude=latitude,longitude=longitude)
