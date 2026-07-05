# WeatherAgent 🌩️🤖

WeatherAgent is an intelligent, Multi-Agent Orchestration System built using Google's Agent Development Kit (ADK) and powered by Gemini 2.5 Flash.

Instead of relying on a single agent running multiple tools, this project showcases advanced Agentic AI behavior by dividing responsibilities among a team of specialized sub-agents. A primary supervisor agent (root_agent) acts as an orchestra conductor, dynamically analyzing user requests and executing seamless handoffs between specialized worker agents to resolve complex, multi-step travel and weather queries.

## 🚀 Features
- 🤝 **Multi-Agent Hierarchy:** Scalable design separating architectural roles (Orchestrator vs. Specialists).

- 🌍 **Autonomous Coordination:** coordinate_agent translates raw city names into latitude and longitude coordinates.

- 🌦️ **Isolated Environment Execution:** weather_agent focuses strictly on consuming geographic telemetry via the Open-Meteo API.

- 🔄 **State-Aware Handoffs:** Employs ADK's native transfer_to_agent protocol to forward conversation context dynamically between sub-agents.

- 🧱 **Telemetry & Performance Monitoring:** Native OpenTelemetry integration tracking execution latency and token usage.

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
    │   └── root_prompts.py
    │
    ├── utils/
    │   └── weather_codes.py
    │   └── urls.py
    │   └── environment.py
    │
    └── .gitignore

```
## 🛠️ How It Works (Multi-Agent Handoff Flow)
The system breaks down a user request by passing the conversational context along a structured multi-agent graph:

- root_agent (The Supervisor): Receives the initial query, evaluates the available sub-agent descriptions, and routes the task to the appropriate specialist.

- coordinate_agent (The Geocoder): Invokes the get_coordinates tool to resolve city names into raw geographical data points, then triggers a handoff.

- weather_agent (The Meteorologist): Receives the coordinates, invokes the fetch_weather tool, parses numeric WMO codes into human-readable text conditions via an internal dictionary, and returns the final answer.

### Execution Blueprint

Step 1: User Query Input
```
What is the weather in Mysuru?
```
Step 2: Orchestration & Specialist Handoff Graph
```
[root_agent] ──► transfer_to_agent("coordinate_agent")
                        │
                        └──► Run: get_coordinates("Mysuru")
                                  │
                                  └──► transfer_to_agent("weather_agent")
                                            │
                                            └──► Run: fetch_weather(lattitude, longitude)
```
Step 3: Response Generation
```
🤖 WeatherAgent: "The current weather in Mysuru is 23.2°C with light intensity drizzle..."
```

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

