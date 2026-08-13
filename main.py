from agent.orchestrator import CodingAgent


def main():
    repo = input("GitHub repo (e.g. username/repo-name): ").strip()
    issue_number = int(input("Issue number to fix: ").strip())

    agent = CodingAgent(repo)
    agent.solve_issue(issue_number)


if __name__ == "__main__":
    main()
