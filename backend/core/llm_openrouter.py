# backend/core/llm_openrouter.py --LangChain v0.2 modern LLM interface.

# We use:

# ChatOpenAI from langchain-openai

# OpenRouter base URL

# Your chosen models
from langchain_openai import ChatOpenAI
from core.config import settings

OPENROUTER_BASE_URL = "https://openrouter.ai/api/v1"

def get_llm(model_name: str, temperature: float = 0.2):
    return ChatOpenAI(
        model=model_name,
        temperature=temperature,
        base_url=OPENROUTER_BASE_URL,
        api_key=settings.OPENROUTER_API_KEY,
        max_retries=2
    )

def get_research_llm():
    return get_llm(settings.RESEARCH_MODEL, temperature=0.1)

def get_reasoning_llm():
    return get_llm(settings.REASONING_MODEL, temperature=0.2)

def get_coding_llm():
    return get_llm(settings.CODING_MODEL, temperature=0.0)

def get_final_llm():
    return get_llm(settings.FINAL_MODEL, temperature=0.15)
