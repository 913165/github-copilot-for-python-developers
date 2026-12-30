from concurrent.futures import ThreadPoolExecutor
from datetime import datetime, timedelta
from threading import Barrier

import requests

url = "http://127.0.0.1:8000"
response = requests.post(
    f"{url}/courses",
    json={
        "title": "Evening Painting",
        "start": (datetime.now() + timedelta(days=1)).isoformat(),
        "seats": 3,
    },
    timeout=10,
)
response.raise_for_status()
course_id = response.json()["id"]
start = Barrier(10)


def book_guest(number):
    start.wait()
    response = requests.post(
        f"{url}/courses/{course_id}/bookings",
        json={"guest_name": f"Guest {number}", "email": f"guest{number}@example.com"},
        timeout=10,
    )
    if response.status_code not in (201, 409):
        raise RuntimeError(f"Unexpected response: {response.status_code} {response.text}")
    return response.status_code


with ThreadPoolExecutor(max_workers=10) as executor:
    results = list(executor.map(book_guest, range(1, 11)))

print("Seats booked:", results.count(201))
print("Conflicts:", results.count(409))
