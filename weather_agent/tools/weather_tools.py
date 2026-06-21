import requests

from weather_agent.environment import COORDINATE_API_LINK, WEATHER_API_LINK

OPEN_METEO_WEATHER_CODES = {
    0: "Clear sky",
    1: "Mainly clear",
    2: "Partly cloudy",
    3: "Overcast",
    45: "Fog",
    48: "Depositing rime fog",
    51: "Drizzle: Light intensity",
    53: "Drizzle: Moderate intensity",
    55: "Drizzle: Dense intensity",
    56: "Freezing Drizzle: Light intensity",
    57: "Freezing Drizzle: Dense intensity",
    61: "Rain: Slight intensity",
    63: "Rain: Moderate intensity",
    65: "Rain: Heavy intensity",
    66: "Freezing Rain: Light intensity",
    67: "Freezing Rain: Heavy intensity",
    71: "Snow fall: Slight intensity",
    73: "Snow fall: Moderate intensity",
    75: "Snow fall: Heavy intensity",
    77: "Snow grains",
    80: "Rain showers: Slight intensity",
    81: "Rain showers: Moderate intensity",
    82: "Rain showers: Violent intensity",
    85: "Snow showers: Slight intensity",
    86: "Snow showers: Heavy intensity",
    95: "Thunderstorm: Slight or moderate",
    96: "Thunderstorm with slight hail",
    99: "Thunderstorm with heavy hail"
}

def fetch_condition(code:int):
    return OPEN_METEO_WEATHER_CODES[code]

def construct_coordinates_url(city:str):
    url = f"{COORDINATE_API_LINK}?q={city}"
    return url

def construct_weather_url(longitude,latitude):
    url = f"{WEATHER_API_LINK}?latitude={latitude}&longitude={longitude}&current_weather=true"
    return url


def get_coordinates(cityName:str):
    """
    Converts a human-readable city name into geographic coordinates.

    Args:
        city_name (str): The name of the city (e.g., 'Paris', 'Tokyo').

    Returns:
        dict: A dictionary containing the 'lat' and 'lon' floats.
    """
    try:
        uri= construct_coordinates_url(city=cityName)
        response= requests.get(uri,timeout=10)
        data =response.json()
        coords = data["features"][0]["geometry"]["coordinates"]
        return {"lat":float(coords[0]),"long":float(coords[1])}


    except requests.exceptions.Timeout:
        print("Error: Request timed out.")
    except requests.exceptions.ConnectionError:
        print("Error: Connection failed.")
    except requests.exceptions.HTTPError as http_err:
        print(f"HTTP error occurred: {http_err}")
    except Exception as err:
        print(f"An unexpected error occurred: {err}")


def fetch_weather(latitude:float,longitude:float):
    """
    Retrieves the live weather report using specific geographic coordinates.

    Args:
        lat (float): The latitude of the location.
        lon (float): The longitude of the location.

    Returns:
        dict: The current temperature and weather conditions.
    """
    try:
        url = construct_weather_url(longitude=longitude,latitude=latitude)
        response = requests.get(url,timeout=10)
        data = response.json()
        temperature = data["current_weather"]["temperature"]
        condition = fetch_condition(code=data["current_weather"]["weathercode"])
        return {"temperature":temperature,"condition":condition}

    except requests.exceptions.Timeout:
        print("Error: Request timed out.")
    except requests.exceptions.ConnectionError:
        print("Error: Connection failed.")
    except requests.exceptions.HTTPError as http_err:
        print(f"HTTP error occurred: {http_err}")
    except Exception as err:
        print(f"An unexpected error occurred: {err}")