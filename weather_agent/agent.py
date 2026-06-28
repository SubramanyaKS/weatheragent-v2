from google.adk.agents.llm_agent import Agent


from weather_agent.tools.geocode_tools import get_coordinates
from weather_agent.tools.weather_tools import fetch_weather

# from weather_agent.src.tools.weather_tools import get_coordinates,fetch_weather

root_agent = Agent(
    model='gemini-2.5-flash',
    name='root_agent',
    description='A weather assistant that looks up conditions using coordinates.',
    instruction='You are a precise weather assistant. Always use get_coordinates first if you only have a city name, then pass those coordinates to fetch_weather. Do not guess weather data.',
    tools=[get_coordinates,fetch_weather]
)
