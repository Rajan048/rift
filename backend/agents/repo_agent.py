import os
import shutil
import git
from datetime import datetime

class RepoAgent:
    def __init__(self, repo_url: str, team_name: str, leader_name: str, base_dir: str = "temp_repos"):
        self.repo_url = repo_url
        self.team_name = team_name
        self.leader_name = leader_name
        self.base_dir = os.path.abspath(base_dir)
        
        # Branch Naming Rule: TEAM_NAME_LEADER_NAME_AI_Fix (Uppercase, underscores)
        self.branch_name = f"{self.team_name}_{self.leader_name}_AI_Fix".upper().replace(" ", "_").replace("-", "_")

        # Unique path for this run to avoid conflicts
        timestamp = datetime.now().strftime("%Y%m%d%H%M%S")
        self.repo_path = os.path.join(self.base_dir, f"{self.branch_name}_{timestamp}")

    def clone_repository(self) -> str:
        """Clones the repository and returns the local path."""
        if os.path.exists(self.repo_path):
            shutil.rmtree(self.repo_path)
        
        print(f"Cloning {self.repo_url} into {self.repo_path}...")
        self.repo = git.Repo.clone_from(self.repo_url, self.repo_path)
        return self.repo_path

    def detect_project_type(self) -> str:
        """Detects if it's a Python project needing specific setup."""
        if os.path.exists(os.path.join(self.repo_path, "requirements.txt")):
            return "python-requirements"
        if os.path.exists(os.path.join(self.repo_path, "pyproject.toml")):
            return "python-poetry-or-pep517"
        return "python-unknown"

    def create_fix_branch(self):
        """Creates and checks out the AI fix branch."""
        print(f"Creating branch: {self.branch_name}")
        new_branch = self.repo.create_head(self.branch_name)
        new_branch.checkout()

    def commit_changes(self, message: str):
        """Commits all changes with [AI-AGENT] prefix."""
        full_message = f"[AI-AGENT] {message}"
        self.repo.git.add("--all")
        self.repo.index.commit(full_message)
        print(f"Committed: {full_message}")

    def push_changes(self):
        """Pushes the changes to the remote repository."""
        origin = self.repo.remote(name='origin')
        origin.push(refspec=f'{self.branch_name}:{self.branch_name}')
        print(f"Pushed branch {self.branch_name} to origin.")
