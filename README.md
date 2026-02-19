# Autonomous DevOps Agent Backend

## Overview
This is the backend service for the **Autonomous CI/CD Healing Agent**, built for the RIFT 2026 Hackathon.
It uses a Multi-Agent System (LangGraph) to autonomously clone, test, fix, and commit code to a GitHub repository.

## Setup

1. **Prerequisites**
   - Python 3.10+
   - Docker (Must be running)
   - OpenAI API Key

2. **Installation**
   ```bash
   cd backend
   python -m venv venv
   source venv/bin/activate  # On Windows: venv\Scripts\activate
   pip install -r requirements.txt
   ```

3. **Environment**
   Copy `.env.example` to `.env` and add your OpenAI API Key.

4. **Running**
   ```bash
   uvicorn main:app --reload
   ```

## Architecture
- `backend/agents/`: Specialized agents (Repo, Test, Fix).
- `backend/sandbox/`: Docker execution environment.
- `backend/results/`: Generates `results.json` for the frontend.

## API
- `POST /analyze`: Start the agent on a repo.
