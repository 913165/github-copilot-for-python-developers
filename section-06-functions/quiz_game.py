def load_questions():
    return [
        {"question": "What is the capital of Norway?", "choices": ["Paris", "Oslo", "Rome"], "answer": "b"},
        {"question": "How many legs does a spider have?", "choices": ["6", "8", "10"], "answer": "b"},
        {"question": "Which planet is red?", "choices": ["Venus", "Saturn", "Mars"], "answer": "c"},
    ]


def ask_question(question):
    print(question["question"])
    for letter, choice in zip("abc", question["choices"]):
        print(letter, choice)
    answer = input("Your answer: ").strip().lower()
    while answer not in ["a", "b", "c"]:
        print("Please type a, b or c")
        answer = input("Your answer: ").strip().lower()
    return answer


def run_quiz(questions):
    score = 0
    wrong_questions = []
    for question in questions:
        if ask_question(question) == question["answer"]:
            print("Right!")
            score += 1
        else:
            print("Wrong, it is", question["answer"])
            wrong_questions.append(question)
    return score, wrong_questions


questions = load_questions()
score, wrong_questions = run_quiz(questions)
print("Score:", score, "of", len(questions))
if wrong_questions:
    print("Second chance")
    score, _ = run_quiz(wrong_questions)
    print("Score:", score, "of", len(wrong_questions))
