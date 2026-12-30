import base64

header = input("Authorization header: ")
encoded = header.removeprefix("Basic ")
username, password = base64.b64decode(encoded).decode("utf-8").split(":", 1)

print("Username:", username)
print("Password:", password)
