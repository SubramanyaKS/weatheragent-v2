import requests

session = requests.Session()

session.headers.update({
    "User-Agent": "WeatherAgent/1.0"
})

DEFAULT_TIMEOUT = 10