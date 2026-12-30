import argparse
import json
import shutil
from pathlib import Path


def undo(folder, log):
    if not log.exists():
        print("No undo log found")
        return

    moves = json.loads(log.read_text(encoding="utf-8"))
    remaining = []
    count = 0

    for source, destination in reversed(moves):
        if Path(source).exists() or Path(source).is_symlink():
            print(f"Skipped: {source} already exists")
            remaining.append([source, destination])
        elif not Path(destination).exists():
            print(f"Skipped: {destination} is missing")
            remaining.append([source, destination])
        else:
            shutil.move(destination, source)
            count += 1

    if remaining:
        log.write_text(json.dumps(list(reversed(remaining))), encoding="utf-8")
    else:
        log.unlink()

    print(f"Moved back {count} files")


def main(args=None):
    parser = argparse.ArgumentParser()
    parser.add_argument("folder", type=Path)
    parser.add_argument("--yes", action="store_true")
    parser.add_argument("--undo", action="store_true")
    options = parser.parse_args(args)

    folder = options.folder.resolve()
    if not folder.is_dir():
        parser.error("FOLDER must be an existing directory")

    log = folder / "tidy_log.json"

    if options.undo:
        undo(folder, log)
        return

    groups = {
        ".jpg": "Pictures", ".png": "Pictures", ".gif": "Pictures",
        ".pdf": "Documents", ".docx": "Documents", ".txt": "Documents",
        ".mp3": "Music", ".wav": "Music",
    }
    moves = json.loads(log.read_text(encoding="utf-8")) if options.yes and log.exists() else []
    count = 0

    for source in sorted(folder.iterdir()):
        if source == log or not source.is_file():
            continue

        destination = folder / groups.get(source.suffix.lower(), "Other") / source.name
        if destination.exists() or destination.is_symlink():
            print(f"Skipped: {destination} already exists")
        elif options.yes:
            destination.parent.mkdir(exist_ok=True)
            shutil.move(str(source), str(destination))
            moves.append([str(source), str(destination)])
            count += 1
            print(f"Moved: {source} -> {destination}")
        else:
            count += 1
            print(f"Would move: {source} -> {destination}")

    if options.yes and count:
        log.write_text(json.dumps(moves), encoding="utf-8")

    print(f"{'Moved' if options.yes else 'Would move'} {count} files")


if __name__ == "__main__":
    main()
