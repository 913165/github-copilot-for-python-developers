big = []

for line in ["red bus", "old car"]:
    for word in line.split():
        if word != "old":
            big.append(word.upper())

print(big)
