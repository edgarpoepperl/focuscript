# Session & Antwortspeicher

# storage.py
import json
from pathlib import Path

DATA_DIR = Path("data/sessions")

def save_session(session_id: str, data: dict):
    DATA_DIR.mkdir(parents=True, exist_ok=True)
    with open(DATA_DIR / f"{session_id}.json", "w") as f:
        json.dump(data, f, indent=2)

def load_session(session_id: str) -> dict:
    with open(DATA_DIR / f"{session_id}.json") as f:
        return json.load(f)
