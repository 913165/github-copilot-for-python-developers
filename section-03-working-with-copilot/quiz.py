import random

score = 0

with open("words.txt") as file:
    words = file.readlines()

random.shuffle(words)

for line in words:
    spanish, english = line.strip().split(",")
    answer = input("What does " + spanish + " mean in English? ").strip().lower()
    for article in ("a ", "an ", "the "):
        if answer.startswith(article):
            answer = answer[len(article):]
            break
    if answer == english:
        print("Correct!")
        score = score + 1
    else:
        print("Incorrect. The answer is " + english + ".")

print("Your score is " + str(score) + " out of " + str(len(words)))
