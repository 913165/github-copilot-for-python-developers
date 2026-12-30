import requests

tests = [
    ("guests", 1), ("guests", 8), ("guests", 0), ("guests", 9),
    ("time", "17:00"), ("time", "21:30"), ("time", "16:59"), ("time", "21:31"),
]

for field, value in tests:
    booking = {"name": "Emma", "guests": 4, "time": "19:30"}
    booking[field] = value
    response = requests.post(
        "http://127.0.0.1:8000/bookings", json=booking, timeout=5
    )
    if response.status_code == 422:
        result = response.json()["detail"][0]["msg"]
    else:
        response.raise_for_status()
        result = "ok"
    print(value, result)
