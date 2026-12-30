import requests

response = requests.get("http://127.0.0.1:8000/bread", timeout=5)
bread = response.json()
print(f"{bread['name']} costs ${bread['price']:.2f}, and {bread['left']} are left.")
