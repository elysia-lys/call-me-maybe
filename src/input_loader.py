import json
from typing import Any


def load_json(file_path: str) -> list[dict[str, Any]]:
    if not file_path.lower().endswith(".json"):
        raise ValueError("File must be a .json file")
    try:
        with open(file_path, "r", encoding="utf-8") as file:
            data = json.load(file)
    except (OSError, json.JSONDecodeError) as e:
        raise ValueError(f"Unable to load JSON file: {e}") from e

    if not isinstance(data, list):
        raise ValueError("JSON content must be in a list")
    for item in data:
        if not isinstance(item, dict):
            raise ValueError("Every item in the list must be a dictionary")

    return data
