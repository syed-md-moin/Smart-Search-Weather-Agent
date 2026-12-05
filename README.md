
# Smart Search & Weather Agent

A conversational AI assistant that combines web search and real-time weather information in a single chat interface.

Built with Python, Streamlit, LangChain, LangGraph, and Groq, the project allows users to ask questions in natural language and receive responses using web search or weather tools.

## Overview

Smart Search & Weather Agent is designed to make information retrieval more convenient through a conversational interface.

Instead of manually searching for information or checking a weather application, users can ask questions directly. The AI agent determines which available tool to use and returns the resulting information in a conversational response.

The application currently supports two main capabilities:

- **Web search:** Retrieve information relevant to a user's question using the configured search tool.
- **Weather lookup:** Retrieve current weather information for a specified city using OpenWeatherMap.

## Features

- Natural language question answering.
- Web search through the Nimble search integration.
- Real-time weather information for supported locations.
- AI-powered tool selection using LangChain.
- Conversational chat interface built with Streamlit.
- In-memory conversation checkpointing using LangGraph.
- Environment-based configuration for API credentials.

## Tech Stack

| Technology | Purpose |
|---|---|
| Python | Application logic |
| Streamlit | Interactive chat interface |
| LangChain | Agent creation and tool integration |
| LangGraph | Agent execution and conversation checkpointing |
| Groq | Language model inference |
| Qwen3.8-27B | Configured language model |
| Nimble | Web search integration |
| OpenWeatherMap | Weather data provider |
| Requests | HTTP requests |
| python-dotenv | Environment variable management |

## How It Works

The application follows a tool-based agent workflow.

```text
              User Question
                    |
                    v
            Streamlit Chat UI
                    |
                    v
             AI Agent (Groq)
                    |
                    v
           Tool Selection
             /          \
            /            \
           v              v
      Web Search      Weather Tool
           |              |
           v              v
      Search Data     Weather Data
           \              /
            \            /
             v          v
             AI Response
                    |
                    v
             Chat Interface
```

### 1. User Input

The user enters a question through the Streamlit chat interface.

### 2. Agent Processing

The agent uses the configured language model to interpret the question and decide whether a web search or weather lookup is required.

### 3. Tool Execution

The selected tool retrieves the requested information.

- The search tool retrieves relevant web information.
- The weather tool requests current weather data from OpenWeatherMap.

### 4. Response Generation

The agent uses the tool results to prepare a response and displays it in the chat interface.

## Project Structure

```text
Smart-Search-Weather-Agent/
│
├── agent.py
├── app.py
├── tools.py
├── requirements.txt
├── .gitignore
└── README.md
```

| File | Description |
|---|---|
| `app.py` | Streamlit interface and chat handling |
| `agent.py` | Agent configuration, model initialization, and memory |
| `tools.py` | Web search and weather tool definitions |
| `requirements.txt` | Python dependencies |
| `.gitignore` | Files excluded from version control |
| `README.md` | Project documentation |

## Getting Started

Follow these steps to run the application locally.

### Prerequisites

- Python 3.10 or later
- pip
- A Groq API key
- An OpenWeatherMap API key
- Access to the configured Nimble search integration

### 1. Clone the Repository

```bash
git clone https://github.com/syed-md-moin/Smart-Search-Weather-Agent.git
```

### 2. Navigate to the Project Directory

```bash
cd Smart-Search-Weather-Agent
```

### 3. Create a Virtual Environment

```bash
python -m venv .venv
```

Activate the environment.

**Windows PowerShell**

```powershell
.venv\Scripts\Activate.ps1
```

**macOS / Linux**

```bash
source .venv/bin/activate
```

### 4. Install Dependencies

```bash
pip install -r requirements.txt
```

### 5. Configure Environment Variables

Create a `.env` file in the project root directory.

Add your API credentials:

```env
GROQ_API_KEY=your_groq_api_key
WEATHER_API_KEY=your_openweathermap_api_key
```

Replace the placeholders with your actual API keys.

The application loads environment variables using `python-dotenv`.

Keep your API credentials private. Never commit your `.env` file to GitHub.

The web search integration may require additional configuration depending on your Nimble account and installed package version.

### 6. Run the Application

```bash
streamlit run app.py
```

Streamlit will start the application and provide a local URL, usually:

```text
http://localhost:8501
```

Open the URL in your browser to interact with the agent.

## Usage

1. Start the application.
2. Open the Streamlit URL in your browser.
3. Enter a question in the chat input.
4. Ask a web search question or request weather information for a city.
5. Read the response generated by the agent.

### Example Questions

**Web Search**

```text
Search for the latest developments in artificial intelligence.
```

```text
Explain how retrieval-augmented generation works.
```

**Weather**

```text
What is the current weather in Chennai?
```

```text
What is the temperature in Tokyo?
```

Weather responses depend on the information returned by OpenWeatherMap.

## Configuration

### Language Model

The agent is configured with the following model:

```python
model=init_chat_model("groq:qwen/qwen3.8-27b")
```

The model can be changed in `agent.py` to another model supported by your Groq account and the installed LangChain integration.

### Web Search

The search tool is initialized in `tools.py`:

```python
search_tool = NimbleSearchTool(
    k=1,
    deep_search=True,
    parsing_type="markdown"
)
```

The current configuration requests one search result and enables deep search with Markdown parsing.

### Weather

The weather tool uses the OpenWeatherMap current weather endpoint:

```text
https://api.openweathermap.org/data/2.5/weather
```

The city and API key are supplied when the request is made.

## Future Improvements

Potential enhancements for future versions include:

- Add weather forecasts and historical weather information.
- Support multiple search providers.
- Improve tool error handling and API response validation.
- Add user-specific conversation sessions.
- Introduce persistent chat history.
- Add source links and citations to search responses.
- Improve the user interface with loading indicators and clearer tool status.
- Add automated tests for the agent and its tools.

## Security Notes

- Store API credentials in environment variables.
- Keep `.env` files out of version control.
- Do not expose API keys in source code, logs, screenshots, or error messages.
- Use unique conversation identifiers for separate users.
- Review the repository's commit history before publishing credentials or other sensitive information.

## Contributing

Contributions, suggestions, and improvements are welcome.

1. Fork the repository.
2. Create a new branch for your changes.
3. Commit your changes with clear messages.
4. Open a pull request describing your improvements.

## License

No license is currently specified in the repository.

If you plan to distribute or allow others to reuse this project, consider adding a license file.

## Author

**Syed Mohammed Moinuddin**

GitHub: [@syed-md-moin](https://github.com/syed-md-moin)

Project Repository: [Smart-Search-Weather-Agent](https://github.com/syed-md-moin/Smart-Search-Weather-Agent)
