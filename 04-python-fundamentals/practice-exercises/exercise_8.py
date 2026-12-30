# Import json for working with JSON files and Path for working with file paths
import json
from pathlib import Path

# Progress dictionary
progress = {
    "name":"Blerta Idrizi",
    "session": "04",
    "completed_exercises": 8
}

# Create a Path object that points to the progress.json file. If it doesn't exist, it creates it after executing the code
output = Path("progress.json")

# Open the json file in writing mode as file and write the content of progress into it
with output.open("w", encoding="utf-8") as file:
    json.dump(progress, file, indent=2, ensure_ascii=False)
