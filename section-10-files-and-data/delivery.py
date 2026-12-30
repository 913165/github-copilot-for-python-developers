import yaml

with open("delivery.yaml") as file:
    delivery = yaml.safe_load(file)
print(delivery["countries"])
print(delivery["open_at"])
