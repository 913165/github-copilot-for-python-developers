from pathlib import Path

file = Path("visitors.txt")
visitors = int(file.read_text()) if file.exists() else 0
visitors += 1
file.write_text(str(visitors))
print(f"Visitor number {visitors}")
