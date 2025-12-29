from pydantic import BaseModel
from typing import Optional, List, Any

class TaskRequest(BaseModel):
    query: str
    use_rag: bool = False
    include_code: bool = False

class AgentStep(BaseModel):
    agent: str
    step_type: str
    content: Any
    timestamp: str

class TaskResponse(BaseModel):
    final_answer: Any                      # Final generated answer text
    steps: List[AgentStep]                 # All agent reasoning steps

    answer_type: str                       # "text", "code", "rag_answer"
    code: Optional[str] = None             # Code block if applicable
    used_agents: Optional[List[str]] = None  # Sidebar agent buttons

    code_output: Optional[str] = None
    chart_base64: Optional[str] = None
