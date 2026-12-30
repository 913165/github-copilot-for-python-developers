from lunch.settings import settings

print(settings)
print(len(settings.secret_key.get_secret_value()))
