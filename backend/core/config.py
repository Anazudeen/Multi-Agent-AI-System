# backend/core/config.py  Stores environment variables + paths + model names.
import os
from dotenv import load_dotenv

load_dotenv()

class Settings:
    PROJECT_NAME: str = "Multi-Agent AI Automation System"
    API_V1_STR: str = "/api/v1"

    # OpenRouter API key
    OPENROUTER_API_KEY: str = os.getenv("OPENROUTER_API_KEY")

    # Models
    RESEARCH_MODEL: str = "nvidia/nemotron-nano-12b-v2-vl:free"
    REASONING_MODEL: str = "nex-agi/deepseek-v3.1-nex-n1:free"
    CODING_MODEL: str = "mistralai/devstral-2512:free"
    FINAL_MODEL: str = "meta-llama/llama-3.3-70b-instruct:free"

    # Vector DB
    CHROMA_DB_PATH: str = "./vectorstore"

    # MLflow
    MLFLOW_TRACKING_URI: str = os.getenv("MLFLOW_TRACKING_URI", "http://localhost:5000")
    MLFLOW_EXPERIMENT: str = "multi_agent_system"

settings = Settings()
