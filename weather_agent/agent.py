from google.adk.agents import Agent
from google.adk.models import Gemini

from weather_agent.prompts.root_prompts import ROOT_INSTRUCTION
from weather_agent.tools.geocode_tools import get_coordinates
from weather_agent.tools.weather_tools import fetch_weather

llm = Gemini(
    model="gemini-3.1-flash-lite",
    max_retries=5,          
    timeout=60.0            
)

coordinate_agent = Agent(
    model=llm,
    name='coordinate_agent',
    # 💡 The root manager routes solely based on this:
    description='Converts city names into latitude/longitude coordinates.', 
    instruction='You are a coordinate lookup utility. Use get_coordinates. Output only raw JSON.',
    tools=[get_coordinates]
)

weather_agent = Agent(
    model=llm,
    name='weather_agent',
    # 💡 The root manager routes solely based on this:
    description='Fetches current weather details using precise geographic coordinates.',
    instruction='You are a weather metric parser. Use fetch_weather. Return a clear text summary.',
    tools=[fetch_weather]
)


root_agent = Agent(
    model=llm,
    name='root_agent',
    description='Main entry routing orchestrator.',
    instruction=ROOT_INSTRUCTION,
    sub_agents=[coordinate_agent, weather_agent]
)