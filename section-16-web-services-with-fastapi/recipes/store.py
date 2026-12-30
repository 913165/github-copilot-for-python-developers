import json
from pathlib import Path

file = Path("recipes.json")


def load_recipes():
    if not file.exists():
        return {}
    data = json.loads(file.read_text(encoding="utf-8"))
    return {int(key): value for key, value in data.items()}


def save_recipes(recipes):
    file.write_text(json.dumps(recipes, indent=2), encoding="utf-8")
