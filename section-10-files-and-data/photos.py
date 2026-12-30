from pathlib import Path

photos = sorted((Path(__file__).parent / "photos").glob("*.jpg"))

for photo in photos:
    print(f"{photo.name}: {photo.stat().st_size} bytes")

print(f"Total: {len(photos)}")
