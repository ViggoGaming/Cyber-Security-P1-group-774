import json
from pathlib import Path

file_path = Path(__file__).resolve().parents[2] / "data" / "articles.json"

def load(roles=None, path_key="roles_manual"):
    if not file_path.exists():
        return []
    items = json.loads(file_path.read_text())
    if roles is None:
        return items
    wanted = set(roles)

    articles = []
    for a in items:
        if any(role in wanted for role in (a.get(path_key) or [])):
            articles.append(a)
    return articles

def role_path_key(label: str) -> str:
    if label == "LLM":
        return "roles_llm"
    elif label == "Manual":
        return "roles_manual"
