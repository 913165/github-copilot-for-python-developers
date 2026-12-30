def find_word(file_name, word):
    matching_lines = []
    with open(file_name, "r", encoding="utf-8") as file:
        for line in file:
            if word.lower() in line.lower():
                matching_lines.append(line.rstrip("\n"))
    return matching_lines


lines = find_word("diary.txt", "fox")

for line in lines:
    print(line)

print("Number of lines:", len(lines))
