# Next Steps: Copilot prompts

Copy a prompt, and paste it into the Copilot chat. Copilot can answer a little differently each time.

## Lecture 1: Job Interview Questions

```text
1. The interviewer (Ask mode):
Be a friendly interviewer for a junior Python developer. Ask me one question about Python basics, wait for my answer, and then say what was good and what was missing. Ask the first question now, only one sentence. Do not change a file, and do not run anything.

2. Your answer (Ask mode):
My answer: a list can be changed, and a tuple cannot. Now say what was good, what was missing, in two short sentences, and ask the next question. Do not change a file, and do not run anything.

3. Five questions (Ask mode):
Which five Python questions come most often in an interview for a junior developer? Only the questions, one short line for each. Do not change a file, and do not run anything.

4. The famous mistake (Agent mode). First type add_guest.py yourself:
def add_guest(name: str, guests: list[str] = []) -> list[str]:
    guests.append(name)
    return guests


print(add_guest("Emma"))
print(add_guest("Noah"))

Then ask:
What is wrong with this function? The second party also has Emma on the list. Repair it with None as the default.

5. How do you work with Copilot? (Ask mode):
Many interviewers ask: How do you work with GitHub Copilot, and how do you make sure that the code is right? Give me an honest answer of a junior developer in three short sentences. Do not change a file, and do not run anything.

6. Your project in one minute (Ask mode):
How do I explain my project Tool Shed in one minute in a job interview? Four short sentences: the problem, what I built, one hard problem and how I solved it, and what comes next. Do not change a file, and do not run anything.

Your turn:
Ten minutes, right now. Answer with your voice!

The finished program is add_guest.py in this folder.
```

## Lecture 2: Thank You

```text
1. Three ideas for your first own project (Ask mode):
I've just finished a Python course. This is what I can do, and this is what I like. Give me three ideas for my first own project: one small, one medium, one brave. One short line for each. Do not change a file, and do not run anything.

Your turn:
Take the small idea, and begin today.
```
