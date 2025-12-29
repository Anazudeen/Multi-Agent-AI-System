# Multi-Agent AI Reasoning & Coding System

A fully automated multi-agent pipeline that performs research, reasoning, RAG retrieval, code generation, and sandboxed execution — returning a structured and clean final answer.

---

## Features

- 🤖 Research Agent – Gathers knowledge & extracts facts
- 🧠 Reasoning Agent – Creates step-by-step reasoning, detects RAG/Code needs
- ⚡ Coding Agent – Writes & executes Python code safely in a sandbox
- 📦 Final Answer Agent – Produces clean output for frontend
- 🔍 RAG Retrieval – Uses ChromaDB vector search for relevant documents
- 🧩 JSON Structured Output – Perfect for frontend rendering
- 📊 Optional Code Execution – Supports Python + matplotlib
- 🔗 OpenRouter Integration – Uses free LLMs for agents
- 📝 MLflow Tracking – Logs research, reasoning, code, outputs
- 🎨 Frontend UI – React-based chat interface with agent history & modals

---

## Tech Stack

- Backend
- FastAPI
- Python
- OpenRouter LLMs
- ChromaDB (vector DB for RAG)
- MLflow (experiment tracking)
- Subprocess Sandbox (safe Python execution)
- Frontend
- React + Vite
- Axios

---

## Other 

- .env for API keys
- Persistent ChromaDB storage

---

## Installation
```bash

### Backend

# Start FastAPI server
cd backend
python -m uvicorn main:app --reload

### Frontend

cd frontend
npm install
npm run dev

### MlFlow
 python -m mlflow ui --port 5000

---

## Project Structure:

backend/
 ├─ agents/                 # Four-agent pipeline
 │   ├─ research_agent.py
 │   ├─ reasoning_agent.py
 │   ├─ coding_agent.py
 │   └─ final_answer_agent.py
 │
 ├─ tools/                  # Utilities
 │   ├─ rag_retrieval.py
 │   ├─ python_executor.py
 │   ├─ web_search.py
 │   └─ logger.py
 │
 ├─ mlops/                  # MLflow + Training
 │   ├─ mlflow_tracking.py
 │   ├─ model_registry.py
 │   └─ training_pipeline.py
 │
 ├─ api/                    # FastAPI routers
 │   ├─ routes.py
 │   ├─ schemas.py
 │   └─ __init__.py
 │
 ├─ core/                   # LLM + config + utils
 │   ├─ llm_openrouter.py
 │   ├─ rag.py
 │   ├─ config.py
 │   └─ utils.py
 │
 └─ main.py                 # FastAPI app entrypoint

frontend/
 ├─ src/
 │   ├─ api/api.js
 │   ├─ components/
 │   ├─ pages/
 │   ├─ styles/
 │   ├─ App.jsx
 │   ├─ main.jsx
 │   └─ index.css
 ├─ index.html
 └─ vite.config.js

---
