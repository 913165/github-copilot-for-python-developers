def half(text):
    try:
        return int(text) / 2
    except ValueError:
        return 0

print(half("8"))
