votes = ["zoo", "beach", "zoo", "museum", "beach", "zoo"]
counts = {}

for place in votes:
    counts[place] = counts.get(place, 0) + 1

for place, count in counts.items():
    print(f"{place}: {count}")

winner = max(counts, key=counts.get)
print(f"Winner: {winner}")
