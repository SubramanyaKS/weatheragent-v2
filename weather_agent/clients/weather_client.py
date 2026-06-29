import requests
from weather_agent.model.weather import WeatherReport
from weather_agent.clients.http import session,DEFAULT_TIMEOUT
from weather_agent.utils.weather_codes import fetch_condition
from weather_agent.utils.urls import construct_weather_url

def weather_fetch(latitude: float, longitude: float)-> WeatherReport:
    try:
        url =construct_weather_url(latitude,longitude)
        response = session.get(url, timeout=DEFAULT_TIMEOUT)
        response.raise_for_status()
        data=response.json()
        current = data.get("current_weather")

        if current is None:
            raise RuntimeError("Weather information unavailable.")

        return WeatherReport(
            temperature=current["temperature"],
            condition= fetch_condition(current["weathercode"]),
            wind_speed= current["windspeed"]
            # "wind_direction": current["winddirection"],
            # "is_day": bool(current["is_day"]),
            # "observation_time": current["time"],
        )

    except requests.exceptions.Timeout as e:
        raise RuntimeError("Weather service timed out.") from e

    except requests.exceptions.ConnectionError as e:
        raise RuntimeError("Unable to connect to weather service.") from e

    except requests.exceptions.RequestException as e:
        raise RuntimeError(f"Weather API request failed: {e}") from e