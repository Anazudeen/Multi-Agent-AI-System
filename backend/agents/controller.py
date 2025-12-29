import json
from agents.research_agent import research_agent
from agents.reasoning_agent import reasoning_agent
from agents.coding_agent import coding_agent
from agents.final_answer_agent import final_answer_agent
from tools.rag_retrieval import rag_search
from tools.logger import log_step
import mlflow

async def run_task(query: str, use_rag: bool = False, include_code: bool = False):
    steps = []
    used_agents = []

    # 1️⃣ Research Agent
    research = await research_agent(query)
    log_step(research)
    steps.append(research)
    used_agents.append("research_agent")
    research_content = research["content"]

    # 2️⃣ Reasoning Agent
    reasoning = await reasoning_agent(research_content, query)
    log_step(reasoning)
    steps.append(reasoning)
    used_agents.append("reasoning_agent")
    parsed = reasoning["content"]

    # Optional RAG
    rag_data = None
    if use_rag or parsed.get("needs_rag", False):
        rag_data = rag_search(query)
        rag_step = {
            "agent": "rag_module",
            "step_type": "rag_results",
            "content": rag_data,
            "timestamp": reasoning["timestamp"]
        }
        steps.append(rag_step)
        answer_type = "rag_answer"
    else:
        answer_type = "text"

    # Optional Coding
    code_output = None
    chart_base64 = None
    code_block = None
    if include_code or parsed.get("needs_code", False):
        coding = await coding_agent(parsed["plan"])
        log_step(coding)
        steps.append(coding)
        used_agents.append("coding_agent")
        code_output = coding.get("content", {}).get("output")
        chart_base64 = coding.get("chart_base64")
        code_block = coding.get("content", {}).get("code")
        answer_type = "code"

    # 3️⃣ Final Answer Agent
    final_answer_agent_output = await final_answer_agent(
        reasoning_json=parsed,
        research_json=research_content,
        coding_json=coding if include_code or parsed.get("needs_code", False) else {},
        query=query,
        used_agents=used_agents
    )
    log_step(final_answer_agent_output)
    steps.append(final_answer_agent_output)

    # ✅ Return FULL JSON for frontend
    final_answer_json = final_answer_agent_output["content"]

    if final_answer_json.get("code"):
        code_block = final_answer_json["code"]
        answer_type = "code"

    # MLflow logging (optional)
    with mlflow.start_run(run_name=query):
        mlflow.log_text(json.dumps(research_content), "research.json")
        mlflow.log_text(json.dumps(parsed), "reasoning.json")
        if code_output:
            mlflow.log_text(code_output, "code_output.txt")
        if code_block:
            mlflow.log_text(code_block, "code_block.txt")
        mlflow.log_text(json.dumps(final_answer_json), "final_answer.json")

    return {
        "final_answer": final_answer_json, 
        "answer_type": answer_type,
        "code": code_block,
        "used_agents": used_agents,
        "steps": steps,
        "code_output": code_output,
        "chart_base64": chart_base64
    }
