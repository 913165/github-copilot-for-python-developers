import requests

for address in ["/rooms", "/pool", "/breakfast"]:
    response = requests.get("http://127.0.0.1:8000" + address, timeout=5)

    if response.status_code >= 500:
        result = "their mistake"
    elif response.status_code >= 400:
        result = "my mistake"
    else:
        result = "fine"

    print(address, response.status_code, result)
