from fastapi import APIRouter, HTTPException
from api.schemas import TaskRequest, TaskResponse, AgentStep
from agents.controller import run_task
import traceback

router = APIRouter()

@router.post("/run-task", response_model=TaskResponse)
async def run_task_handler(request: TaskRequest):
    try:
        result = await run_task(
            query=request.query,
            use_rag=request.use_rag,
            include_code=request.include_code
        )

        steps = [
            AgentStep(
                agent=step["agent"],
                step_type=step.get("type", step.get("step_type", "unknown")),
                content=step["content"],
                timestamp=step["timestamp"]
            )
            for step in result["steps"]
        ]

        return TaskResponse(
            final_answer=result["final_answer"],
            answer_type=result.get("answer_type", "text"),
            code=result.get("code"),
            used_agents=result.get("used_agents", []),
            steps=steps,
            code_output=result.get("code_output"),
            chart_base64=result.get("chart_base64")
        )

    except Exception as e:
        traceback.print_exc()
        raise HTTPException(
            status_code=500,
            detail=f"Agent execution error: {str(e)}"
        )
