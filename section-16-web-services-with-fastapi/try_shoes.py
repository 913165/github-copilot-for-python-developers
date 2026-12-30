import requests

addresses = {
    "/shoes/sale": 200,
    "/shoes/0": 500,
    "/shoes/abc": 422,
    "/shoes?max_price=cheap": 422,
    "/shoes?color=purple": 200,
}

for address in addresses:
    response = requests.get("http://127.0.0.1:8000" + address, timeout=5)
    if response.status_code == addresses[address]:
        result = "right"
    else:
        result = "wrong"
    print(address, response.status_code, result)
