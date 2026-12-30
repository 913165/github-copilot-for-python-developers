import base64
import json

token = input("Token: ")

for part in token.split(".")[:2]:
    padding = "=" * (-len(part) % 4)
    data = base64.urlsafe_b64decode(part + padding)
    print(json.dumps(json.loads(data), indent=2))
