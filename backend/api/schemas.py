from pydantic import BaseModel, HttpUrl
from typing import List, Optional

class AnalyzeRequest(BaseModel):
    github_url: str
    team_name: str
    leader_name: str

class FixDetail(BaseModel):
    file: str
    bug_type: str
    line_number: int
    commit_message: str
    status: str

class AnalyzeResponse(BaseModel):
    repository_url: str
    team_name: str
    branch_name: str
    status: str
    total_failures: int
    total_fixes: int
    start_time: str
    end_time: str
    duration: str
    score: int
    history: List[dict]
    fixes: List[FixDetail]
