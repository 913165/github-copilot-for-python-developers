import requests

url = "http://127.0.0.1:8000/bookings"

response = requests.patch(url + "/1", json={"time": "20:00"}, timeout=5)
print(response.status_code)
response.raise_for_status()

response = requests.delete(url + "/2", timeout=5)
print(response.status_code)
response.raise_for_status()

response = requests.get(url, timeout=5)
print(response.status_code)
response.raise_for_status()
print(response.json())
