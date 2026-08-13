import os
import subprocess
from datetime import datetime


class GitManager:
    """Handles cloning and Git operations."""

    def __init__(self):
        self.agent_path = os.path.dirname(
            os.path.dirname(os.path.abspath(__file__))
        )

        self.workspace_dir = os.path.join(
            self.agent_path,
            "workspace",
        )

    @staticmethod
    def _run(command, cwd=None):
        result = subprocess.run(
            command,
            capture_output=True,
            text=True,
            cwd=cwd,
        )

        if result.returncode != 0:
            raise RuntimeError(
                f"Command failed: {' '.join(command)}\n"
                f"stdout: {result.stdout}\n"
                f"stderr: {result.stderr}"
            )

        return result

    def clone(self, repo):
        """Clone the repository into a unique workspace."""

        os.makedirs(self.workspace_dir, exist_ok=True)

        repo_name = repo.split("/")[-1]

        # Create a unique directory for every agent run.
        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")

        workspace_name = f"{repo_name}_{timestamp}"

        repo_path = os.path.join(
            self.workspace_dir,
            workspace_name,
        )

        clone_url = f"https://github.com/{repo}.git"

        print(f"   Cloning {repo}...")
        print(f"   Workspace: {repo_path}")

        self._run(
            [
                "git",
                "clone",
                clone_url,
                repo_path,
            ],
            cwd=self.workspace_dir,
        )

        return repo_path

    def create_branch(self, repo_path, branch_name):
        self._run(
            [
                "git",
                "checkout",
                "-b",
                branch_name,
            ],
            cwd=repo_path,
        )

    def commit(self, repo_path, message):
        self._run(
            [
                "git",
                "add",
                "-A",
            ],
            cwd=repo_path,
        )

        self._run(
            [
                "git",
                "commit",
                "-m",
                message,
            ],
            cwd=repo_path,
        )

    def push(self, repo_path, branch_name):
        self._run(
            [
                "git",
                "push",
                "-u",
                "origin",
                branch_name,
            ],
            cwd=repo_path,
        )