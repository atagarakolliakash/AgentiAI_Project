from pathlib import Path


def repo_agent(state):

    repo_path = state["repo_path"]

    repo = Path(repo_path)

    if not repo.exists():
        raise FileNotFoundError(
            f"Repository not found: {repo_path}"
        )

    state["execution_log"].append(
        f"Repository validated: {repo_path}"
    )

    return state