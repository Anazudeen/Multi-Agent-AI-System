# backend/agents/coding_agent.py

import re
from core.llm_openrouter import get_coding_llm
from tools.python_executor import run_python_sandbox
from core.utils import timestamp
from textwrap import dedent
import logging

def extract_clean_code(raw: str):
    """
    Extract valid python code from LLM output safely.
    """

    # If model used fenced code blocks, extract only content inside them
    fenced = re.search(r"```(?:python)?\s*(.*?)```", raw, re.DOTALL)
    if fenced:
        return fenced.group(1).strip()

    # Otherwise return raw stripped version
    return raw.strip()


async def coding_agent(task: str):
    """
    Coding Agent: Generates Python code and executes safely.
    """

    llm = get_coding_llm()

    prompt = f"""
You are the CODING AGENT.

RULES:
- Output ONLY valid Python 3 code.
- No markdown, no comments, no explanations.
- Only code that can run as-is.

Task:
{task}

Return ONLY Python code.
"""

    llm_raw = llm.invoke(prompt).content.strip()
    logging.info("RAW LLM CODE RESPONSE:\n" + llm_raw)

    clean_code = extract_clean_code(llm_raw)

    # Remove accidental leading indentation
    clean_code = dedent(clean_code)

    try:
        output, chart_base64 = run_python_sandbox(clean_code)
    except Exception as e:
        output = f"Execution Error: {str(e)}"
        chart_base64 = None

    return {
        "agent": "coding_agent",
        "type": "python_code_execution",
        "content": {
            "code": clean_code,
            "output": output,
            "chart_base64": chart_base64
        },
        "timestamp": timestamp()
    }
