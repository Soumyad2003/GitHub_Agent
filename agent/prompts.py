def build_planning_prompt(issue, structure):
    return f"""
You are an expert software engineer working as an autonomous coding agent.

A GitHub issue needs to be fixed.

ISSUE:
Title: {issue['title']}

Body:
{issue['body']}

REPOSITORY STRUCTURE:
{structure}

Your job:
1. Identify which files need to change.
2. Explain your approach in 2-3 sentences.
3. List the exact files that should be read before making changes.

Respond ONLY with valid JSON in this exact structure:
{{
    "approach": "your approach in 2-3 sentences",
    "files_to_read": ["path/to/file1.py", "path/to/file2.py"]
}}
"""


def build_fix_prompt(issue, plan, file_contents):
    files_context = "\n\n".join(
        f"--- {path} ---\n{content}"
        for path, content in file_contents.items()
    )

    return f"""
You are an expert software engineer fixing a GitHub issue.

ISSUE:
Title: {issue['title']}

Body:
{issue['body']}

YOUR APPROACH:
{plan['approach']}

CURRENT FILE CONTENTS:
{files_context}

Write the complete fixed version of every file that needs to change.

Respond ONLY with valid JSON in this exact structure:
{{
    "changes": [
        {{
            "path": "path/to/file.py",
            "content": "full file content here"
        }}
    ],
    "pr_description": "description of what was fixed and why"
}}

Important:
- Return complete file contents, not patches.
- Do not omit unchanged portions of a file that needs to be replaced.
- Do not use markdown code fences around the JSON.
"""
