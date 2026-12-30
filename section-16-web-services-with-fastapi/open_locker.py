import requests

number = input("Locker number: ")
code = input("Code: ")
response = requests.post(
    f"http://127.0.0.1:8000/lockers/{number}/open",
    params={"code": code},
    timeout=5,
)

if response.ok:
    print("Your parcel:", response.json()["parcel"])
else:
    print(response.json()["detail"])
