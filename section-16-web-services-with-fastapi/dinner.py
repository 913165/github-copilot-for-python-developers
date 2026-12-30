import random

import requests

response = requests.get(
    "http://127.0.0.1:8000/recipes", params={"max_minutes": 30}, timeout=5
)
response.raise_for_status()
recipes = list(response.json().values())

if not recipes:
    print("No recipes found.")
else:
    recipe = random.choice(recipes)
    print("Title:", recipe["title"])
    print("Minutes:", recipe["minutes"])
    print("Ingredients:", ", ".join(recipe["ingredients"]))
