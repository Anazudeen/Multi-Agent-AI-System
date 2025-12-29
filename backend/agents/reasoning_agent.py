# backend/agents/reasoning_agent.py -- Reasoning Agent (safe JSON output)
import json, re
from core.llm_openrouter import get_reasoning_llm
from core.utils import timestamp

async def reasoning_agent(research_json: dict, query: str):
    """
    Reasoning Agent: Determines plan, needs_code, needs_rag
    """

    llm = get_reasoning_llm()

    prompt = f"""
You are the REASONING AGENT.

RULES:
- Output ONLY valid JSON.
- No markdown, no commentary.

Required JSON:
{{
  "plan": "string",
  "needs_code": true or false,
  "needs_rag": true or false
}}

User query: "{query}"
Research summary: {json.dumps(research_json)}

Return ONLY JSON:
"""

    raw = llm.invoke(prompt).content.strip()
    match = re.search(r"\{.*\}", raw, re.DOTALL)
    if not match:
        raise ValueError(f"Reasoning agent did not return JSON. Got: {raw}")

    parsed = json.loads(match.group(0))

    return {
        "agent": "reasoning_agent",
        "type": "reasoning_plan",
        "content": parsed,
        "timestamp": timestamp()
    }
