# OpenRouter Agent with AgentSDK

An AI agent architecture using AgentSDK and OpenRouter for free LLM access, with example API tools and a Streamlit frontend.

## Features

- 🤖 Agent framework using AgentSDK
- 🆓 Free LLM access via OpenRouter
- 🛠️ Example API tools (Weather, Wikipedia)
- 🐳 Docker support
- 🎨 Streamlit web interface

## Setup

### 1. Get OpenRouter API Key

1. Go to [OpenRouter](https://openrouter.ai/)
2. Sign up and get your API key
3. Copy `.env.example` to `.env` and add your key

### 2. Local Setup (without Docker)

```bash
# Install dependencies
pip install -r requirements.txt

# Copy environment file
copy .env.example .env

# Edit .env and add your OPENROUTER_API_KEY

# Run the app
streamlit run frontend/app.py
```

### 3. Docker Setup (recommended)

```bash
# Copy environment file
copy .env.example .env

# Edit .env and add your OPENROUTER_API_KEY

# Build and run with Docker Compose
docker-compose up --build
```

**Windows PowerShell:**
```powershell
.\docker.ps1 build         # Build images
.\docker.ps1 up            # Start containers
.\docker.ps1 down          # Stop containers
.\docker.ps1 restart       # Restart containers
.\docker.ps1 logs          # View logs
.\docker.ps1 clean         # Stop and remove volumes
```

**Windows CMD:**
```cmd
docker.bat build           # Build images
docker.bat up              # Start containers
docker.bat down            # Stop containers
docker.bat restart         # Restart containers
docker.bat logs            # View logs
docker.bat clean           # Stop and remove volumes
```

**Linux/Mac (Makefile):**
```bash
make build                 # Build images
make up                    # Start containers
make down                  # Stop containers
make restart               # Restart containers
make logs                  # View logs
make clean                 # Stop and remove volumes
```

The app will be available at http://localhost:8501

## Available Tools

The agent has access to these API tools:

- **get_weather**: Get current weather for any city
- **search_wikipedia**: Search and get summaries from Wikipedia

## Example Queries

Try asking:
- "What's the weather in Paris?"
- "Tell me about artificial intelligence"
- "What's the temperature in Tokyo?"
- "Search Wikipedia for quantum computing"

## Free LLM Models

OpenRouter provides several free models:
- `meta-llama/llama-3.2-3b-instruct:free`
- `google/gemma-2-9b-it:free`
- `mistralai/mistral-7b-instruct:free`

Change the MODEL in `.env` to use a different one.

## Architecture

```
┌─────────────────┐
│   Streamlit UI  │
└────────┬────────┘
         │
┌────────▼────────┐
│  OpenRouter     │
│     Agent       │
└────────┬────────┘
         │
    ┌────┴────┐
    │         │
┌───▼──┐  ┌──▼────┐
│ Tools│  │  LLM  │
│ API  │  │OpenRtr│
└──────┘  └───────┘
```
