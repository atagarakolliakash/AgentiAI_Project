from typing import TypedDict, List, Dict, Any


class Finding(TypedDict):
    file: str
    vulnerability: str
    severity: str
    confidence: int
    cwe: str
    evidence: str
    remediation: str


class AgentState(TypedDict):
    repo_path: str

    source_files: List[str]

    suspicious_files: List[str]

    findings: List[Finding]

    report_file: str

    execution_log: List[str]