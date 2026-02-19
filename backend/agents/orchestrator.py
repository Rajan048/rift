from typing import TypedDict, List, Dict
import os
import json
from langgraph.graph import StateGraph, END
from backend.agents.repo_agent import RepoAgent
from backend.agents.test_runner_agent import TestRunnerAgent
from backend.agents.fix_agent import FixAgent
from backend.sandbox.executor import SandboxExecutor
from backend.api.schemas import AnalyzeResponse, FixDetail
from datetime import datetime

class AgentState(TypedDict):
    repo_url: str
    team_name: str
    leader_name: str
    repo_path: str
    iteration: int
    max_retries: int
    errors: List[Dict]
    fixes: List[Dict]
    status: str
    start_time: str

class Orchestrator:
    def __init__(self):
        self.sandbox = SandboxExecutor()
        self.test_runner = TestRunnerAgent(self.sandbox)
        self.fix_agent = FixAgent()
        
        # Build graph
        self.workflow = StateGraph(AgentState)
        self.workflow.add_node("setup", self.setup_repo)
        self.workflow.add_node("test", self.run_tests)
        self.workflow.add_node("fix", self.apply_fixes)
        
        self.workflow.set_entry_point("setup")
        self.workflow.add_edge("setup", "test")
        self.workflow.add_conditional_edges(
            "test",
            self.check_test_results,
            {
                "fix": "fix",
                "end": END
            }
        )
        self.workflow.add_edge("fix", "test")
        
        self.app = self.workflow.compile()

    def setup_repo(self, state: AgentState):
        repo_agent = RepoAgent(state["repo_url"], state["team_name"], state["leader_name"])
        repo_path = repo_agent.clone_repository()
        repo_agent.create_fix_branch()
        return {"repo_path": repo_path, "status": "SETUP_COMPLETE"}

    def run_tests(self, state: AgentState):
        results = self.test_runner.run_tests(state["repo_path"])
        full_errors = results.get("errors", [])
        
        # Update iteration count if coming from fix loop
        new_literation = state["iteration"] + 1 if state["status"] == "FIXING" else state["iteration"]
        
        return {
            "errors": full_errors, 
            "iteration": new_literation,
            "status": "TESTING"
        }

    def check_test_results(self, state: AgentState):
        if not state["errors"]:
            return "end" # Success
        
        if state["iteration"] >= state["max_retries"]:
            return "end" # Max retries reached, failed
            
        return "fix"

    def apply_fixes(self, state: AgentState):
        errors = state["errors"]
        repo_path = state["repo_path"]
        applied_fixes = state.get("fixes", [])
        
        # Only fix the first error for iterative stability
        target_error = errors[0]
        
        code_fix = self.fix_agent.generate_fix(repo_path, target_error)
        
        try:
            # Applying fix logic (simplistic overwrite for hackathon)
            # In a real scenario, use libraries to patch strings safely
            # Here we assume code_fix contains the updated file content
            # or we blindly append/overwrite if it's precise.
            
            # For this prototype, I will assume FixAgent returns the whole file content
            # and we overwrite it.
            
            file_path = os.path.join(repo_path, target_error['file'])
            with open(file_path, "w", encoding="utf-8") as f:
                f.write(code_fix)
            
            # Commit processing
            repo_agent = RepoAgent(state["repo_url"], state["team_name"], state["leader_name"], base_dir="temp_repos")
            # Re-attach to repo at path
            repo_agent.repo = git.Repo(repo_path)
            
            commit_msg = f"Fix {target_error['type']} in {target_error['file']}"
            repo_agent.commit_changes(commit_msg)
            repo_agent.push_changes()
            
            fix_record = {
                "file": target_error['file'],
                "bug_type": target_error['type'],
                "line_number": target_error['line'],
                "commit_message": commit_msg,
                "status": "✓ Fixed"
            }
            applied_fixes.append(fix_record)

        except Exception as e:
            print(f"Failed to apply fix: {e}")
            fix_record = {
                "file": target_error['file'],
                "bug_type": target_error['type'],
                "line_number": target_error['line'],
                "commit_message": "Failed to apply fix",
                "status": "✗ Failed"
            }
            applied_fixes.append(fix_record)

        return {"fixes": applied_fixes, "status": "FIXING"}

    async def run(self, repo_url: str, team_name: str, leader_name: str):
        start_time = datetime.now()
        initial_state = AgentState(
            repo_url=repo_url,
            team_name=team_name,
            leader_name=leader_name,
            repo_path="",
            iteration=0,
            max_retries=5,
            errors=[],
            fixes=[],
            status="STARTING",
            start_time=start_time.isoformat()
        )
        final_state = await self.app.ainvoke(initial_state)
        
        # Prepare results
        end_time = datetime.now()
        duration = end_time - start_time
        
        status = "PASSED" if not final_state["errors"] else "FAILED"
        if final_state["status"] == "FAILED": # Explicit failure state
             status = "FAILED"

        results = {
            "repository_url": repo_url,
            "team_name": team_name,
            "branch_name": f"{team_name}_{leader_name}_AI_Fix".upper().replace(" ", "_").replace("-", "_"),
            "status": status,
            "total_failures": len(final_state.get("errors", [])),
            "total_fixes": len(final_state.get("fixes", [])),
            "start_time": start_time.isoformat(),
            "end_time": end_time.isoformat(),
            "duration": str(duration),
            "score": 100 - (len(final_state.get("fixes", [])) * 2), # Dummy scoring logic
            "history": [], # Populate if history is tracked in state
            "fixes": final_state.get("fixes", [])
        }
        
        from backend.utils.json_writer import save_results
        save_results(results)
        
        return results
