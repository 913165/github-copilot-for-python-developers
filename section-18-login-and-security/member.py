import requests

url = "http://127.0.0.1:8000"
email = input("Email: ")
password = input("Password: ")

response = requests.post(
    f"{url}/token",
    data={"username": email, "password": password},
    timeout=10,
)

if response.status_code in (401, 422):
    print("Sorry, the email or password is wrong.")
else:
    response.raise_for_status()
    token = response.json()["access_token"]
    response = requests.get(
        f"{url}/me",
        headers={"Authorization": f"Bearer {token}"},
        timeout=10,
    )
    response.raise_for_status()
    print(response.json()["name"])
