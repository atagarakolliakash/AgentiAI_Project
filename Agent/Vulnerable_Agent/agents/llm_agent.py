from pathlib import Path
import json
import ollama

from config import OLLAMA_MODEL


PROMPT_TEMPLATE = """
You are a Senior Application Security Engineer.

Analyze the supplied Java source code.

Identify:

1. SQL Injection (CWE-89)
2. JPQL Injection
3. Native Query Injection

Return ONLY valid JSON.

Format:

[
  {
    "vulnerability":"SQL Injection",
    "severity":"Critical",
    "confidence":95,
    "cwe":"CWE-89",
    "evidence":"...",
    "remediation":"..."
  }
]

CODE:

{code}
"""

def clean_json(text):

    text = text.strip()

    if text.startswith("```json"):
        text = text.replace("```json", "", 1)

    if text.startswith("```"):
        text = text.replace("```", "", 1)

    if text.endswith("```"):
        text = text[:-3]

    return text.strip()


def analyze_file(file_path):

    try:

        code = Path(file_path).read_text(
            encoding="utf-8",
            errors="ignore"
        )

        code = code[:8000]

        # prompt = PROMPT_TEMPLATE.format(
        #     code=code
        # )
        
        prompt = f"""
        You are a Senior Application Security Engineer.

        Analyze the supplied Java source code.
        
        Identify:
        1. SQL Injection (CWE-89)
        2. JPQL Injection
        3. Native Query Injection
        4. sql_injection
        5. jpql_injection
        6. native_query_injection
        7. vulnerabilities
        
        Return ONLY valid JSON.
        
        CODE:
        
        {code}
        """

        response = ollama.chat(
            model=OLLAMA_MODEL,
            messages=[
                {
                    "role": "user",
                    "content": prompt
                }
            ]
        )

        content = response["message"]["content"]
        content = clean_json(content)
        

        try:
            return json.loads(content)

        except Exception as ex:
            print(f"JSON Parse Error: {ex}")
            print("Response:")
            print(content[:1000])
            return []

    except Exception as ex:
        
        print("=" * 80)
        print(f"FILE: {file_path}")
        print(f"ERROR TYPE: {type(ex)}")
        print(f"ERROR: {repr(ex)}")
        print("=" * 80)

        # print(
        #     f"LLM error on {file_path}: {ex}"
        # )

        return []


def llm_agent(state):

    findings = []

    files = state["suspicious_files"]

    for file_path in files:

        result = analyze_file(
            file_path
        )

        for finding in result:
            
            if not isinstance(finding, dict):
                print(f"Skipping invalid finding type: {type(finding)}")
                print(f"Finding: {finding}")
                continue

            finding["file"] = file_path

            findings.append(
                finding
            )

    state["findings"] = findings

    state["execution_log"].append(
        f"LLM findings: {len(findings)}"
    )

    return state