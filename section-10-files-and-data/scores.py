import json

scores = {1: "Emma", 2: "Jack"}
with open("scores.json", "w") as file:
    json.dump(scores, file)

with open("scores.json") as file:
    scores = json.load(file)
print(scores["1"])
