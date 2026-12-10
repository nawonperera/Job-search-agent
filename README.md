<div align="center">
      <h1>ReAct Search Agent</h1>
      <p>A Python ReAct-style web search agent built with LangChain, OpenAI, and Tavily Search, returning structured answers with source URLs via   
      Pydantic.</p>
</div>

## Features

- **Web Search Tooling:** Uses `TavilySearch` (`langchain-tavily`) to retrieve up-to-date web results.
- **Structured Output:** Enforces a typed `AgentResponse` schema (`answer` and `sources`) using Pydantic.
- **Environment Config:** Loads API keys from `.env` via `python-dotenv`.

## Prerequisites

- Python `>=3.14`
- [`uv`](https://docs.astral.sh/uv/) package manager
- An OpenAI API key
- A Tavily API key

## Setup

1. **Install dependencies:**

   ```bash
   uv sync
   ```

2. **Configure environment variables:**

   Create a `.env` file in the project root:

   ```env
   OPENAI_API_KEY=your_openai_api_key
   TAVILY_API_KEY=your_tavily_api_key
   ```

## Usage

Run the agent:

```bash
uv run main.py
```

By default, `main.py` invokes the agent with a sample query and prints the structured `AgentResponse` containing the answer and source URLs.

## Project Structure

```text
react-search-agent/
├── main.py            # Agent setup, Pydantic schemas (Source, AgentResponse), and entry point
├── pyproject.toml     # Project metadata and dependencies
├── uv.lock            # Locked dependency versions
└── README.md
```

## Formatting

This project includes `black` and `isort` in its dependencies:

```bash
uv run black .
uv run isort .
```
