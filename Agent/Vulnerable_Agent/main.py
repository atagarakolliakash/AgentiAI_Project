from rich import print

from graph import build_graph


def main():

    repo_path = input(
        "Enter repository path: "
    ).strip()

    graph = build_graph()

    initial_state = {
        "repo_path": repo_path,
        "source_files": [],
        "suspicious_files": [],
        "findings": [],
        "report_file": "",
        "execution_log": []
    }

    result = graph.invoke(
        initial_state
    )

    print("\n")
    print("=" * 60)
    print("[green]Scan Complete[/green]")
    print("=" * 60)

    print(
        f"Report: {result['report_file']}"
    )

    print(
        f"Findings: {len(result['findings'])}"
    )


if __name__ == "__main__":
    main()