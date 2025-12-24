# CL Verification Agent System (Google ADK)

This project implements a multi-agent system for verifying Changelists (CLs) using the Google Agent Development Kit (ADK) pattern.

## Architecture
- **Orchestrator**: Manages the workflow using a sequential `process_cl` pipeline.
- **Intake Agent**: Collects data from multiple sources in parallel (`run_parallel`).
- **Reasoning Agent**: Analyzes risk using historical data.
- **Decision Agent**: Applies policies to make final verification decisions.
- **Publisher Agent**: Logs results to Sheets/Buganizer.

## How to Run

### 1. User Interface (Recommended)
Double-click `run_app.bat` or run:
```bash
streamlit run ui/app.py
```
Access the dashboard at `http://localhost:8501`.

### 2. Command Line
Run the orchestrator verification flow directly:
```bash
python agents/orchestrator.py
```

## Configuration
- Ensure `requirements.txt` is installed: `pip install -r requirements.txt`
- Set `GOOGLE_APPLICATION_CREDENTIALS` if connecting to real Vertex AI (currently uses mock/fallback logic for local dev).
