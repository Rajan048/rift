from fastapi import APIRouter, BackgroundTasks, HTTPException
from backend.api.schemas import AnalyzeRequest, AnalyzeResponse
from backend.agents.orchestrator import Orchestrator
import uuid

router = APIRouter()
orchestrator = Orchestrator()

# In-memory store for demo purposes; use Redis/DB in prod
tasks = {}

@router.post("/analyze", response_model=Dict[str, str])
async def analyze_repo(request: AnalyzeRequest, background_tasks: BackgroundTasks):
    task_id = str(uuid.uuid4())
    tasks[task_id] = {"status": "processing"}

    async def run_agent():
        try:
            result = await orchestrator.run(
                repo_url=request.github_url,
                team_name=request.team_name,
                leader_name=request.leader_name
            )
            tasks[task_id] = {"status": "completed", "result": result}
        except Exception as e:
            tasks[task_id] = {"status": "failed", "error": str(e)}

    background_tasks.add_task(run_agent)
    return {"task_id": task_id, "message": "Analysis started"}

@router.get("/status/{task_id}")
async def get_status(task_id: str):
    task = tasks.get(task_id)
    if not task:
        raise HTTPException(status_code=404, detail="Task not found")
    return task
