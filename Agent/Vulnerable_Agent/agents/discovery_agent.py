from pathlib import Path

from config import SUPPORTED_EXTENSIONS


def discovery_agent(state):

    repo_path = Path(state["repo_path"])

    source_files = []

    for ext in SUPPORTED_EXTENSIONS:

        for file in repo_path.rglob(f"*{ext}"):

            if "target" in str(file):
                continue

            if ".git" in str(file):
                continue

            source_files.append(
                str(file)
            )

    state["source_files"] = source_files

    state["execution_log"].append(
        f"Discovered {len(source_files)} source files"
    )

    return state