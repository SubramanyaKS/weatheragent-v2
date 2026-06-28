import os
from dotenv import load_dotenv

load_dotenv()

GEMINI_API_KEY = os.getenv("GEMINI_API_KEY")
COORDINATE_API_LINK= os.getenv("COORDINATE_API_LINK")
WEATHER_API_LINK = os.getenv("WEATHER_API_LINK")