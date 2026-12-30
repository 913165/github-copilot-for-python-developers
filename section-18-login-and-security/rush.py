from concurrent.futures import ThreadPoolExecutor
from threading import Barrier

import requests

BASE_URL = "http://localhost:8000"
PASSWORD = "evening-school-password"
COUNT = 10

tokens = []

for number in range(1, COUNT + 1):
    email = f"member{number}@example.com"
    requests.post(
        f"{BASE_URL}/users",
        json={"name": f"member{number}", "email": email, "password": PASSWORD},
        timeout=10,
    )
    response = requests.post(
        f"{BASE_URL}/token",
        data={"username": email, "password": PASSWORD},
        timeout=10,
    )
    response.raise_for_status()
    tokens.append(response.json()["access_token"])

barrier = Barrier(COUNT)


def book(token):
    barrier.wait()
    response = requests.post(
        f"{BASE_URL}/courses/1/bookings",
        headers={"Authorization": f"Bearer {token}"},
        timeout=30,
    )
    return response.status_code


with ThreadPoolExecutor(max_workers=COUNT) as executor:
    statuses = list(executor.map(book, tokens))

print(f"Got a seat: {sum(200 <= status < 300 for status in statuses)}")
print(f"Got 409: {statuses.count(409)}")
