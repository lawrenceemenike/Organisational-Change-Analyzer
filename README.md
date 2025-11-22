# Organizational Change Analyzer

A prototype system that simulates an organization, runs a multi-agent analysis pipeline using `phi-3` (or compatible SLM), and visualizes the results in a Streamlit dashboard.

## Features

- **Synthetic Data Generation**: Creates realistic employee data, org charts, and performance metrics.
- **Multi-Agent Pipeline**: 6-agent LangGraph workflow:
  - Structural Systems Agent
  - Behavioral & Cultural Dynamics Agent
  - Economic & Financial Impact Agent
  - Policy/Compliance & Risk Agent
  - Change Readiness & Adoption Agent
  - Evaluator & Synthesis Node
- **Interactive Dashboard**: Streamlit UI with heatmaps, resistance maps, and financial scorecards.
- **Persistence**: Stores runs in Postgres (metadata) and Qdrant (vectors).

## Prerequisites

- Docker & Docker Compose
- Python 3.11+
- A local LLM endpoint (e.g., Ollama running `phi3`) or OpenAI API key.

## Quick Start

1. **Clone the repository**
2. **Start Infrastructure**
   ```bash
   docker-compose up -d postgres qdrant
   ```
3. **Install Dependencies**
   ```bash
   pip install -r requirements.txt
   ```
4. **Run the App**
   ```bash
   streamlit run app/main.py
   ```

## Configuration

- **LLM Endpoint**: Set `PHI3_ENDPOINT` env var (default: `http://localhost:11434/v1`).
- **Database**: Set `DATABASE_URL` (default: sqlite for local, postgres for docker).

## Architecture

The system uses a **LangGraph** state machine to orchestrate agents. Each agent is a specialized prompt running on `phi-3`. The state is passed between agents, accumulating reports until the final synthesis.

## Project Structure

- `app/`: Streamlit application code.
- `src/agents/`: Agent definitions and prompts.
- `src/core/`: LangGraph orchestration logic.
- `src/data/`: Synthetic data generator.
- `src/models/`: Pydantic schemas.
- `src/db/`: Database and Vector DB adapters.

## License

MIT
