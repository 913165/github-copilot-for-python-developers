import requests

key = {"X-Shop-Key": "demo-key"}
response = requests.get("http://127.0.0.1:8000/dogs", headers=key, timeout=5)
print(response.status_code, response.json())
