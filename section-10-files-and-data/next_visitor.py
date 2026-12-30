from pathlib import Path

count = Path("visitors.txt").read_text()
count = int(count) + 1
print(count)
