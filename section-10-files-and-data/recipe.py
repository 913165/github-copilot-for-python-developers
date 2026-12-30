import json

with open("recipe.json", encoding="utf-8") as file:
    recipe = json.load(file)

print(recipe["name"])

for ingredient in recipe["ingredients"]:
    amount = ingredient["amount"] * 6 / recipe["servings"]
    print(f'{amount:g} {ingredient["unit"]} {ingredient["name"]}')
