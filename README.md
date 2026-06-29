# WeatherAgent 🌩️🤖

WeatherAgent is an intelligent, multi-tool weather assistant built using Google's Agent Development Kit (ADK) and powered by Gemini 2.5 Flash.

Instead of relying on hardcoded logic, this agent showcases true Agentic AI behavior by autonomously chaining separate utility tools to resolve a single user request. For example, if a user queries a location by its city name, the agent intelligently calls a geocoding tool to resolve the coordinates before executing the final weather payload tool.

## 🚀 Features

- 🌍 Convert city names into coordinates
- 🌦️ Get real-time weather using Open-Meteo API
- 🤖 Powered by Google ADK (Gemini model)
- 🧠 Tool-based architecture (modular & scalable)
- ⚡ Clean separation: tools, services, and clients
- 🧾 Structured responses for consistent LLM output

## 🏗️ Architecture

```
User
  ↓
ADK Agent (Gemini)
  ↓
Tools Layer
  ├── get_coordinates()
  └── fetch_weather()
  ↓
Service Layer
  ├── geocode_services
  └── weather_services
  ↓
Client Layer
  ├── geocode_client (latlng API)
  └── weather_client (Open-Meteo API)

```

## 🏗️ Project Architecture

The codebase follows the strict hierarchical directory layout expected by the Google ADK runtime parser:

```
WeatherAgent-v2/
│
├── .env                        # Local developer environment variables & API Keys
├── requirements.txt            # Python ecosystem dependencies
├── README.md                   # Project documentation
├── .gitignore
│
└── weather_agent/
    │
    ├── agent.py                  # root_agent (ADK entrypoint)
    │
    ├── tools/
    │   ├── geocode_tools.py
    │   └── weather_tools.py
    │
    ├── services/
    │   ├── geocode_services.py
    │   └── weather_services.py
    │
    ├── clients/
    │   ├── http.py
    │   ├── geocode_client.py
    │   └── weather_client.py
    │
    ├── models/
    │   ├── coordinates.py
    │   └── weather.py
    │
    ├── prompts/
    │   └── system_prompts.py
    │
    ├── utils/
    │   └── weather_codes.py
    │   └── urls.py
    │   └── environment.py
    │
    └── .gitignore

```
## 🛠️ How It Works (Tool Chaining)

The agent uses a combination of two tools registered directly inside its LLM runtime execution graph:

- get_coordinates: Translates a string input (e.g., "Delhi") into exact geographic latitude and longitude points.

- fetch_weather: Takes a specific `latitude` and `longitude` float parameter configuration and queries Open-Meteo to return real-time data conditions.

Because Open-Meteo returns numeric World Meteorological Organization (WMO) codes natively, the agent parses the numbers through an internal mapping dictionary (`OPEN_METEO_WEATHER_CODES`) to seamlessly speak back clear, human-readable text conditions (e.g., "Overcast" or "Heavy Rain") to the end-user.

Step 1: User asks a question
```
What is the weather in Mysuru?
```
Step 2: Agent decides tools
```
Calls get_coordinates("Mysuru")
Gets latitude & longitude
Calls fetch_weather(lat, lon)
```
Step 3: Response generation

Agent converts structured data into natural language.

## 🚀 Local Quickstart Setup

You can develop, execute, and interact with this project 100% locally on your machine using a free trial API Key from Google AI Studio. No Google Cloud or Vertex AI billing configuration is required.

### 1. Clone the Repository & Install Dependencies

```
git clone https://github.com/SubramanyaKS/WeatherAgent-v2.git
cd WeatherAgent-v2
pip install -r requirements.txt

```
Make sure your requirements.txt includes at least:

```
google-adk>=0.1.0
python-dotenv
requests
```

### 2. Configure Your Local Variables
Create a file named .env in the root folder of the project:

```
# Force ADK to skip Vertex AI cloud infrastructure
GOOGLE_GENAI_USE_VERTEXAI=False

# Insert your personal API Key from Google AI Studio
GOOGLE_API_KEY="AIzaSyYourActualKeyHere..."

# Mitigate 429 Rate Limits on the Free Tier with auto-backoff rules
ADK_TRIGGER_MAX_RETRIES=5
ADK_TRIGGER_RETRY_BASE_DELAY=2.0
ADK_TRIGGER_RETRY_MAX_DELAY=30.0

#Weather and geocoding API link
WEATHER_API_LINK=https://api.open-meteo.com/v1/forecast
COORDINATE_API_LINK=https://api.latlng.work/api
```
**Note**: Feel free to use any Weather API.

### 4. Run the Agent
Depending on your ADK setup:

```
adk run weather_agent

```
or:
```
python -m weather_agent.agent

```

### 3. Launch the Local Development UI
Run the native ADK parsing scanner to spin up a web interface directly in your browser:

```
adk web
```

This boots up a local server instance (typically at http://localhost:8000). You can type conversational queries like "Should I bring an umbrella to Paris today?" and actively watch the terminal logs display the agent deciding to execute its structural tools in sequence.

## 🔮 Future Roadmap
- Multi-Agent Orchestration: Refactoring the root supervisor agent to delegate work down to a dedicated WeatherSubAgent and a TravelPackingAgent.

- Session Preference Memory: Implementing ADK context scrapers to remember user-specific temperature preferences (Celsius vs. Fahrenheit) across chat rotations.

- Evaluation Pipelines: Hooking up automated evaluation frameworks to test accuracy and detect tool selection degradation.

