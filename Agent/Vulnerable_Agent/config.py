from pathlib import Path
import os

BASE_DIR = Path(__file__).parent

REPORT_DIR = BASE_DIR / "reports"
REPORT_DIR.mkdir(exist_ok=True)

PROMPT_DIR = BASE_DIR / "prompts"
PROMPT_DIR.mkdir(exist_ok=True)
OLLAMA_MODEL = "qwen3:8b"

SUPPORTED_EXTENSIONS = [
    ".java",
    ".kt",
    ".sql",
    ".xml"
]

MAX_CHUNK_SIZE = 4000