# backend/agents/final_answer_agent.py
import json, re
from core.llm_openrouter import get_final_llm
from core.utils import timestamp

async def final_answer_agent(reasoning_json, research_json, coding_json, query, used_agents):
    """
    Final Answer Agent: Combines all outputs into clean JSON
    """

    llm = get_final_llm()

    prompt = f"""
You are the FINAL ANSWER AGENT.

RULES:
- Output ONLY JSON.
- No markdown, no commentary.
- EXACT structure:

{{
  "final_answer": "Readable final explanation",
  "code": "",
  "code_output": "",
  "rag_used": false,
  "used_agents": []
}}

User query: {query}
Reasoning agent output: {json.dumps(reasoning_json)}
Research agent output: {json.dumps(research_json)}

Return ONLY JSON:
"""

    raw = llm.invoke(prompt).content.strip()
    match = re.search(r"\{.*\}", raw, re.DOTALL)
    if not match:
        raise ValueError("Final agent did not return valid JSON.")

    parsed = {
        "summary": research_json.get("summary", ""),
        "key_points": research_json.get("key_points", []),
        "examples": research_json.get("examples", []),
        "sources": research_json.get("sources", []),
        "code": reasoning_json.get("code", ""),  # optional
        "code_output": coding_json.get("content", {}).get("output", "") if coding_json else "",
    }


    return {
        "agent": "final_answer_agent",
        "type": "final_answer",
        "content": parsed,
        "timestamp": timestamp(),
        "used_agents": used_agents
    }
