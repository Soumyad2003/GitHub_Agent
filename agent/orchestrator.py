from agent.gemini import GeminiClient
from agent.github_client import GitHubClient
from agent.git_manager import GitManager
from agent.file_manager import FileManager
from agent.prompts import build_planning_prompt, build_fix_prompt
from agent.utils import extract_json


class CodingAgent:
    """Coordinates the complete autonomous coding workflow."""

    def __init__(self, repo):
        self.repo = repo
        self.github = GitHubClient()
        self.git = GitManager()
        self.files = FileManager()
        self.gemini = GeminiClient()

    def solve_issue(self, issue_number):
        print(f"\n1. Fetching issue #{issue_number}...")
        issue = self.github.get_issue(self.repo, issue_number)
        print(f"   Title: {issue['title']}")

        print("\n2. Cloning repository...")
        repo_path = self.git.clone(self.repo)
        print(f"   Local repository: {repo_path}")

        print("\n3. Reading repo structure...")
        structure = self.files.get_structure(repo_path)

        print("\n4. Analyzing the issue and planning the fix...")
        planning_prompt = build_planning_prompt(issue, structure)
        plan_text = self.gemini.generate(planning_prompt, 2000)
        plan = extract_json(plan_text)

        print(f"   Approach: {plan['approach']}")
        print(f"   Files to read: {plan['files_to_read']}")

        print("\n5. Reading relevant files...")
        file_contents = {}

        for filepath in plan["files_to_read"]:
            file_contents[filepath] = self.files.read(repo_path, filepath)
            print(f"   Read: {filepath}")

        print("\n6. Generating the fix...")
        fix_prompt = build_fix_prompt(issue, plan, file_contents)
        fix_text = self.gemini.generate(fix_prompt, 4000)
        fix = extract_json(fix_text)

        print("\n7. Applying changes...")
        for change in fix["changes"]:
            self.files.write(repo_path, change["path"], change["content"])
            print(f"   Updated: {change['path']}")

        print("\n8. Creating branch, commit, push and PR...")
        branch_name = f"fix/issue-{issue_number}"

        self.git.create_branch(repo_path, branch_name)
        self.git.commit(repo_path, f"fix: {issue['title']}")
        self.git.push(repo_path, branch_name)

        pr_url = self.github.create_pull_request(
            repo=self.repo,
            repo_path=repo_path,
            title=f"Fix #{issue_number}: {issue['title']}",
            body=fix["pr_description"],
            branch_name=branch_name,
        )

        print(f"\n   PR created: {pr_url}")
        print("\nDone.")
