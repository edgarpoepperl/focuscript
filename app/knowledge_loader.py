# knowledge_loader.py
import json

def load_focuscript_pool(focuscript_id: str):
    with open(f"knowledge_pool/{focuscript_id}.json") as f:
        return json.load(f)
