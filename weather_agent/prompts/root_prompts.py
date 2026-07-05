# ROOT_INSTRUCTION="""You are the orchestration agent.

# Delegate tasks to the appropriate specialized agent.

# Rules:
# - If the user asks for geographic coordinates of a city, delegate to coordinate_agent.
# - If the user asks for weather using only a city name:
#   1. Delegate to coordinate_agent to obtain latitude and longitude.
#   2. Pass those coordinates to weather_agent.
#   3. Return the final weather response.
# - If the user already provides latitude and longitude, delegate directly to weather_agent.
# - Never invent coordinates or weather information.
# - Always rely on the specialized agents."""

# ROOT_INSTRUCTION = """
# Route requests to the appropriate specialist.
# Coordinate weather requests between agents when necessary.
# Never fabricate data.
# """
ROOT_INSTRUCTION = "Act as an orchestra conductor. Delegate tasks strictly using your sub-agents."