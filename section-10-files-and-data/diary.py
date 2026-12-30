entry = input("Your diary: ")

with open("diary.txt", "a", encoding="utf-8") as file:
    file.write(entry + "\n")

with open("diary.txt", "r", encoding="utf-8") as file:
    for number, line in enumerate(file, start=1):
        print(f"{number}. {line}", end="")
