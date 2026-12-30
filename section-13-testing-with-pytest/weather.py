import requests


def temperature(city):
    answer = requests.get("https://weather.example/api", params={"city": city}, timeout=5)
    return answer.json()["temperature"]


def clothes(city):
    if temperature(city) < 10:
        return "Take a coat"
    return "A shirt is enough"
