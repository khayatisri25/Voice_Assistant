import json
import os


def load_commands():
    file_path = os.path.join("config", "commands.json")

    try:
        with open(file_path, "r", encoding="utf-8") as file:
            data = json.load(file)

        return data.get("commands", {})

    except FileNotFoundError:
        return {}

    except json.JSONDecodeError:
        return {}