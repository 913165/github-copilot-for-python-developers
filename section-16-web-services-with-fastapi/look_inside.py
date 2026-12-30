import requests

response = requests.get("http://127.0.0.1:8000/rooms", timeout=5)
request = response.request

print("Method:", request.method)
print("URL:", request.url)
print("User-Agent:", request.headers["User-Agent"])
print()
print("Status:", response.status_code, response.reason)
print("Content-Type:", response.headers.get("Content-Type"))
print("Text:", response.text)
