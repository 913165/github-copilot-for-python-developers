# Working with Copilot: Copilot prompts

Copy a prompt, and paste it into the Copilot chat. Copilot can answer a little differently each time.

## Lecture 1: Introduction

```text
Ask mode:
I am new to Python. How can a program roll a dice? Answer in two short sentences, no code.

Plan mode:
Plan a small dice game. I roll, the computer rolls, and the higher number wins. Give me 4 short steps, no code yet.

Agent mode:
Create dice_game.py from this plan. Keep it short and simple for a beginner, no comments.

Your turn:
What small program can a beginner build in one hour?
```

## Lecture 2: Ask Mode

```text
Open mystery.py and click the plus sign next to the file name first.

1. What does this program do? I am a beginner, so answer in two short sentences.
2. What does [::-1] mean? Show it with the word hello, in one short sentence.
3. What will it print for Level, with a capital L, and why? One or two short sentences.

Copilot trick (open birthday.py):
I get TypeError: can only concatenate str (not "int") to str. Give me one small hint, not the answer. I want to fix it myself.

Your turn (open reading.py):
What happens if I read 0 pages a day?

Files in this folder: mystery.py, birthday.py (with the mistake, so you can fix it)
```

## Lecture 3: Plan Mode

```text
1. Choose Plan, then:
Plan a small packing list program in Python, in one new file packing.py. I type the number of days, and if the weather is hot or cold. Then it prints what I should pack. I am a beginner, so keep the plan to 4 or 5 short steps. If something is not clear, ask me first.

My answers:
- Basic clothes and toiletries
- No, show an error and stop
- One shirt and one pair of socks per day

2. Copilot trick, before you start:
Add a phone charger to every trip. And what did I forget? Tell me one important thing, and put it in the plan.

3. Click Start Implementation.

Your turn:
Plan a program for your weekly shopping. Answer the questions, and then ask: What did I forget?

The finished program is packing.py in this folder.
```

## Lecture 4: Agent Mode

```text
1. Choose Agent, then:
Create a small word quiz. Put 5 easy Spanish words with their English meaning in words.txt, one pair per line, like perro,dog. In quiz.py, read the file, ask me each word, and show my score at the end. Keep it short and simple for a beginner, no functions and no comments. Then run it and check that it works.

2. Click Keep All, run it, and answer: a dog

3. In the same chat:
When I answer "a dog", it says incorrect. Accept answers with a, an or the too. And ask the words in a different order every time. Change only what is needed, and run it again.

Copilot trick:
Write a new message while the agent works, and press Enter. For example: Only 3 words, please.

Your turn:
Open words.txt and add five words you want to learn. Run the quiz again. You don't need Copilot for that.

The finished files are quiz.py and words.txt in this folder. Keep both in the same folder.
```

## Lecture 5: Writing Clear Prompts

```text
A clear prompt has four parts: goal, input, example, rules.

1. The unclear prompt (Agent mode):
Make a Python program for the cost of my trip.

2. The clear prompt, in a new chat:
Create fuel.py. It calculates how much petrol money each person pays for a car trip. Ask for the distance in km, the litres per 100 km, the price per litre, and the number of people. Example: 300 km, 6 litres, price 2, 3 people, so each person pays 12.00. Keep it short and simple for a beginner, no functions, no checks and no comments.

3. A clear follow-up, in the same chat:
Also show the petrol cost for the whole car, before the line for each person. Example: Total cost 36.00. Change nothing else.

Copilot trick:
Click the microphone in the chat and say your prompt. Correct the text, then send it. This is a preview feature: switch it on in the Copilot settings first.

Your turn:
How many hours do you sleep in one year? Write a clear prompt for this program, with all four parts.

The finished program is fuel.py in this folder. trip_cost.py is the long program from the unclear prompt.
```
