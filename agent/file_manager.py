import os


class FileManager:
    """Handles repository file reading, writing and structure scanning."""

    EXCLUDED_DIRS = {
        ".git",
        "node_modules",
        "venv",
        ".venv",
        "__pycache__",
    }

    def get_structure(self, repo_path):
        files = []

        for root, dirs, filenames in os.walk(repo_path):
            dirs[:] = [
                directory
                for directory in dirs
                if directory not in self.EXCLUDED_DIRS
            ]

            for filename in filenames:
                full_path = os.path.join(root, filename)
                relative_path = os.path.relpath(
                    full_path,
                    repo_path,
                )
                files.append(relative_path)

        return "\n".join(files)

    def read(self, repo_path, filepath):
        full_path = os.path.join(repo_path, filepath)

        try:
            with open(full_path, "r", encoding="utf-8") as file:
                return file.read()
        except FileNotFoundError:
            return f"File not found: {filepath}"

    def write(self, repo_path, filepath, content):
        full_path = os.path.join(repo_path, filepath)
        directory = os.path.dirname(full_path)

        if directory:
            os.makedirs(directory, exist_ok=True)

        with open(full_path, "w", encoding="utf-8") as file:
            file.write(content)
