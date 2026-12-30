# Import Path from pathlib to work with file paths
from pathlib import Path

# Create a Path object representing notes.txt
path = Path("notes.txt")

# Open the file in append mode and automatically close it afterward
with open(path, "a", encoding="utf-8") as file:
    # Append study notes to the file
    file.write("TOPIC: CONTEXT MANAGERS IN PYTHON\n")
    file.write("A context manager automatically manages resource setup and cleanup.\n")
    file.write("The 'with' statement ensures cleanup even if an exception occurs.\n")

# Read the entire file content into a string
content = path.read_text(encoding="utf-8")

# Print the file content to the terminal
print(f"Content of the file notes.txt:\n\n{content}")