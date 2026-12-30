scores = [45, 82, 67, 90, 58]

print("Low to high:", sorted(scores))
print("High to low:", sorted(scores, reverse=True))
print("Original:", scores)

scores.sort()
print("Sorted list:", scores)
print("Highest:", max(scores))
print("Lowest:", min(scores))
print("Average:", sum(scores) / len(scores))
