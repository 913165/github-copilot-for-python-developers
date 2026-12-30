import yaml

with open("settings.yaml", "r") as file:
    settings = yaml.safe_load(file)

if not isinstance(settings, dict):
    print("Error: settings must be a mapping.")
    raise SystemExit

if "name" not in settings:
    print("Error: name is missing.")
    raise SystemExit

if "max_guests" not in settings:
    print("Error: max_guests is missing.")
    raise SystemExit

if type(settings["max_guests"]) is not int or settings["max_guests"] <= 0:
    print("Error: max_guests must be a whole number greater than 0.")
    raise SystemExit

print(settings["name"])
print(f"How many guests: {settings['max_guests']}")
print("Drinks:", ", ".join(settings["drinks"]))
