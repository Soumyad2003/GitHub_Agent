import json
import subprocess


class GitHubClient:
    """Handles GitHub issue and pull-request operations through gh CLI."""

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

    def get_issue(self, repo, issue_number):
        result = self._run([
            "gh",
            "issue",
            "view",
            str(issue_number),
            "--repo",
            repo,
            "--json",
            "title,body,labels,comments",
        ])

        return json.loads(result.stdout)

    def create_pull_request(
        self,
        repo,
        repo_path,
        title,
        body,
        branch_name,
    ):
        result = self._run([
            "gh",
            "pr",
            "create",
            "--repo",
            repo,
            "--title",
            title,
            "--body",
            body,
            "--head",
            branch_name,
        ], cwd=repo_path)

        return result.stdout.strip()
