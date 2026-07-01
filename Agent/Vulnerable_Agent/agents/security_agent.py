from pathlib import Path
import re


SUSPICIOUS_PATTERNS = [

    # JDBC Statement
    r"createStatement\s*\(",

    # Native SQL
    r"createNativeQuery\s*\(",

    # Hibernate SQL Query
    r"createSQLQuery\s*\(",

    # EntityManager Query
    r"createQuery\s*\(",

    # Raw SQL
    r"SELECT\s+\*",
    r"INSERT\s+INTO",
    r"UPDATE\s+\w+",
    r"DELETE\s+FROM",

    # String Concatenation
    r"\".*\"\s*\+",

    # Request Parameters
    r"getParameter\s*\(",

    # Spring Request Param
    r"@RequestParam",

    # JDBC execution
    r"executeQuery\s*\(",
    r"executeUpdate\s*\("

]


def contains_sqli_pattern(content):

    matches = []

    for pattern in SUSPICIOUS_PATTERNS:

        if re.search(
            pattern,
            content,
            re.IGNORECASE
        ):
            matches.append(pattern)

    return matches


def security_agent(state):

    suspicious_files = []

    for file_path in state["source_files"]:

        try:

            content = Path(
                file_path
            ).read_text(
                encoding="utf-8",
                errors="ignore"
            )

            matches = contains_sqli_pattern(
                content
            )

            if matches:

                suspicious_files.append(
                    file_path
                )

        except Exception:
            continue

    state["suspicious_files"] = suspicious_files

    state["execution_log"].append(
        f"Potential SQLi files: {len(suspicious_files)}"
    )

    return state