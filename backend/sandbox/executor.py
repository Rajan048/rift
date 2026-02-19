import docker
import os

class SandboxExecutor:
    def __init__(self, image_name: str = "python:3.10-slim"):
        self.client = docker.from_env()
        self.image_name = image_name

    def run_command(self, repo_path: str, command: str) -> str:
        """Runs a command inside a Docker container with the repo mounted."""
        abs_repo_path = os.path.abspath(repo_path)
        
        try:
            container = self.client.containers.run(
                self.image_name,
                f"sh -c '{command}'",
                volumes={abs_repo_path: {'bind': '/app', 'mode': 'rw'}},
                working_dir="/app",
                detach=True,
                remove=False  # Keep it to inspect logs if needed, but we'll clean up
            )
            
            # Wait for command to finish
            container.wait()
            logs = container.logs().decode('utf-8')
            container.remove()
            return logs

        except docker.errors.ContainerError as e:
            return f"Container Error: {str(e)}"
        except Exception as e:
            return f"Execution Error: {str(e)}"
