# Autonomous Coding Workflow Agent

An autonomous coding agent that reads a GitHub issue, understands the codebase, uses Gemini to plan and implement the fix, and automatically opens a pull request.

The project is designed as a simple, modular Python application where each major functionality is separated into its own file.

## Features

- Fetches GitHub issues using GitHub CLI
- Automatically clones the target repository
- Scans the repository structure
- Uses Google Gemini to analyze the issue
- Identifies the files that need to be changed
- Reads the relevant source files
- Generates the required code changes
- Applies changes to the cloned repository
- Creates a dedicated Git branch
- Commits and pushes the changes
- Automatically creates a GitHub pull request
- Uses `.env` for API configuration
- Keeps generated repositories isolated inside `workspace/`

## Architecture

```text
GitHub Issue
     │
     ▼
┌───────────────┐
│    main.py    │
└───────┬───────┘
        │
        ▼
┌────────────────────┐
│    Orchestrator    │
└─────────┬──────────┘
          │
    ┌─────┼───────────────┬─────────────┐
    │     │               │             │
    ▼     ▼               ▼             ▼
 Gemini  GitHub          Git          Files
 Client  Client         Manager      Manager
    │
    ▼
 Gemini
 Planning + Code Generation
```

## Project Structure

```text
coding-agent/
│
├── agent/
│   ├── __init__.py
│   ├── orchestrator.py       # Main agent workflow
│   ├── gemini.py             # Gemini API integration
│   ├── github_client.py      # GitHub issue and PR operations
│   ├── git_manager.py        # Clone, branch, commit and push
│   ├── file_manager.py       # File reading, writing and scanning
│   ├── prompts.py            # Gemini prompts
│   └── utils.py              # JSON response handling
│
├── workspace/
│   └── .gitkeep              # Runtime workspace for cloned repositories
│
├── main.py                   # Application entry point
├── .env                      # Local environment variables
├── .env.example              # Environment variable template
├── .gitignore
├── requirements.txt
└── README.md
```

## Prerequisites

Make sure the following are installed:

- Python 3.10+
- Git
- GitHub CLI
- A GitHub account
- A Gemini API key

Check your installations:

```powershell
python --version
git --version
gh --version
```

## Installation

### 1. Clone the project

```powershell
git clone <your-coding-agent-repository>
cd coding-agent
```

### 2. Create a virtual environment

```powershell
python -m venv .venv
```

Activate it:

```powershell
.\.venv\Scripts\Activate.ps1
```

### 3. Install dependencies

```powershell
pip install -r requirements.txt
```

## Environment Configuration

Create a `.env` file in the project root.

```text
GEMINI_API_KEY=your_gemini_api_key_here
GEMINI_MODEL=gemini-3.6-flash
```

You can use `.env.example` as a template.

The `.env` file contains your actual API key and should **never be committed to GitHub**.

The `.gitignore` file already excludes `.env`.

## Gemini API Key

Create your Gemini API key through Google AI Studio.

Then add it to:

```text
.env
```

Example:

```text
GEMINI_API_KEY=your_actual_api_key
GEMINI_MODEL=gemini-3.6-flash
```

The application loads these values automatically using `python-dotenv`.

## GitHub Authentication

The agent uses GitHub CLI for GitHub issue and pull-request operations.

Authenticate GitHub CLI:

```powershell
gh auth login
```

Check authentication:

```powershell
gh auth status
```

Make sure the authenticated GitHub account has permission to clone the target repository and create pull requests.

## Running the Agent

Start the application with:

```powershell
python main.py
```

The application will ask for the GitHub repository:

```text
GitHub repo (e.g. username/repo-name):
```

Enter:

```text
Soumyad2003/test
```

Then enter the issue number:

```text
Issue number to fix:
```

For example:

```text
1
```

## Example Workflow

Suppose the repository contains:

```text
test/
└── app.py
```

and `app.py` contains:

```python
def add_numbers(a, b):
    return a - b
```

You create GitHub Issue #1:

```text
Fix add_numbers function

The add_numbers function should add two numbers,
but it currently subtracts them.
```

Run:

```powershell
python main.py
```

Enter:

```text
GitHub repo (e.g. username/repo-name): Soumyad2003/test
Issue number to fix: 1
```

The agent performs the following workflow:

```text
1. Fetch GitHub Issue #1
          ↓
2. Clone the repository
          ↓
3. Read repository structure
          ↓
4. Ask Gemini to plan the fix
          ↓
5. Read relevant files
          ↓
6. Ask Gemini to generate the fix
          ↓
7. Apply the changes
          ↓
8. Create fix/issue-1 branch
          ↓
9. Commit the changes
          ↓
10. Push the branch
          ↓
11. Create a Pull Request
```

## Workspace

The agent automatically clones target repositories into:

```text
workspace/
```

Each execution gets its own workspace:

```text
workspace/
├── test_20260813_203500/
├── test_20260813_204200/
└── ...
```

These repositories are temporary runtime data and are **not committed to GitHub**.

Only the following placeholder is tracked:

```text
workspace/.gitkeep
```

## Security

Never commit your actual API key.

Your project should contain:

```text
.env
```

locally, but `.env` should remain ignored by Git.

The repository contains:

```text
.env.example
```

which shows the required environment variables without exposing any secrets.

Example:

```text
GEMINI_API_KEY=your_gemini_api_key_here
GEMINI_MODEL=gemini-3.6-flash
```

## Dependencies

The project uses:

- `google-genai` — Gemini API integration
- `python-dotenv` — loads environment variables from `.env`

GitHub and Git operations are handled through the GitHub CLI and Git.

Install all Python dependencies with:

```powershell
pip install -r requirements.txt
```

## Error Handling

The application checks the result of Git and GitHub CLI commands.

If a command fails, the agent raises an error containing the command output so that the failure can be diagnosed.

Gemini responses are also parsed and validated as JSON before changes are applied.

## Future Improvements

Possible extensions include:

- Automated test execution after generating a fix
- Self-review of generated changes
- Iterative fixing when tests fail
- Support for multiple GitHub issues
- Support for additional LLM providers
- Improved repository context and code search
- Automated cleanup of old workspace directories
- GitHub API integration instead of GitHub CLI
- Human approval before creating a pull request
- More robust validation of AI-generated changes

## License

This project is intended for learning and experimentation with autonomous software engineering workflows.
