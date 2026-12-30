import requests

response = requests.post(
    "http://127.0.0.1:8000/things",
    json={"name": "umbrella", "place": "Bus 12", "color": "blue"},
    timeout=5,
)
response.raise_for_status()
print(response.status_code)
print(f"The thing's number is {response.json()['number']}.")
