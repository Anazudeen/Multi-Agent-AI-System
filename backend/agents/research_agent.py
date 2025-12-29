# backend/agents/research_agent.py -- Research Agent (web search + summarization)

import json, re
from core.llm_openrouter import get_research_llm
from core.utils import timestamp

async def research_agent(query: str):
    """
    Research Agent: Returns structured JSON with summary, key_points, examples, sources.
    """

    llm = get_research_llm()

    prompt = f"""
You are the RESEARCH AGENT.

RULES:
- Output ONLY JSON.
- Use EXACT structure:

{{
  "summary": "Short easy-to-understand explanation",
  "key_points": ["point1", "point2", "point3"],
  "examples": ["example1", "example2"],
  "sources": ["source1", "source2"]
}}

User query: {query}

Return ONLY JSON:
"""

    result = llm.invoke(prompt).content.strip()
    match = re.search(r"\{.*\}", result, re.DOTALL)
    if not match:
        raise ValueError(f"Research agent did not return JSON. Got: {result}")

    parsed = json.loads(match.group(0))

    return {
        "agent": "research_agent",
        "type": "research_summary",
        "content": parsed,
        "timestamp": timestamp()
    }
