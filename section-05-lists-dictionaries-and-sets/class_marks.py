marks = {
    "Emma": [4, 5, 5],
    "Jack": [3, 4, 2],
    "Olivia": [5, 5, 4],
}

print(marks["Emma"])
print(marks["Jack"][1])

marks["Jack"].append(5)

for name, pupil_marks in marks.items():
    average = sum(pupil_marks) / len(pupil_marks)
    print(f"{name}: {average:.1f}")
