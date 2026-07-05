import requests
from weather_agent.clients.http import session,DEFAULT_TIMEOUT
from weather_agent.model.coordinates import Coordinates
from weather_agent.utils.urls import construct_coordinates_url

def geocode_fetch(city_name: str):
    """Fetch latitude and longitude for a city."""

    url = construct_coordinates_url(city_name)

    try:
        response = session.get(url, timeout=DEFAULT_TIMEOUT)
        response.raise_for_status()

        data = response.json()

        features = data.get("features", [])
        if not features:
            raise ValueError(f"City '{city_name}' not found.")

        feature = features[0]

        coordinates = feature["geometry"]["coordinates"]
        properties = feature.get("properties", {})

        return Coordinates(
        latitude=float(coordinates[1]),
        longitude=float(coordinates[0]),
        city=properties.get("name", city_name),
    )

    except requests.exceptions.RequestException as e:
        raise RuntimeError(f"Failed to contact geocoding service: {e}") from e

