from pathlib import Path

text = (Path(__file__).parent / "notes.txt").read_text()
print(text)
