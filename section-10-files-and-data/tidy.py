from pathlib import Path

dry_run = True
downloads = Path(__file__).parent / "downloads"

for file in sorted(downloads.iterdir(), key=lambda path: path.name):
    if file.is_file():
        folder = downloads / file.suffix[1:]
        if not dry_run:
            folder.mkdir(exist_ok=True)
            file.rename(folder / file.name)
        print(f"{file.name} -> {folder.name}")
