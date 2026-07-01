from pathlib import Path
import json

from config import REPORT_DIR


def report_agent(state):

    report_file = REPORT_DIR / "report.json"

    report = {
        "summary": {
            "total_files": len(
                state["source_files"]
            ),
            "suspicious_files": len(
                state["suspicious_files"]
            ),
            "findings": len(
                state["findings"]
            )
        },
        "findings": state["findings"]
    }

    with open(
        report_file,
        "w",
        encoding="utf-8"
    ) as f:

        json.dump(
            report,
            f,
            indent=2
        )

    state["report_file"] = str(
        report_file
    )

    return state