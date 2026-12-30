# Code Review and Clean Code: Copilot prompts

Copy a prompt, and paste it into the Copilot chat. Copilot can answer a little differently each time.

## Lecture 1: Introduction

```text
1. calc.py (Ask mode):
calc.py works. But what makes it hard to read? Three short points, no code. Do not create a file, and do not run anything.

2. calc.py (Agent mode):
Give everything in calc.py a clear name, and give the numbers 0.9, 50 and 4.99 a name, too, as constants at the top. Change nothing else, the output must stay the same.

3. The next step (Ask mode):
My colleague says, the code works, so why should I clean it? Give me one honest answer in two short sentences. Do not create a file, and do not run anything.

4. The next step (Ask mode):
When should I NOT clean old code? Two short points. Do not create a file, and do not run anything.

Copilot trick, let it give points for your names (Ask mode):
Rate these names from 1 to 10, and give me a better one: data, x2, do_stuff, price_with_tax, flag. A small table with the name, the points, and the better name. No other text. Do not create a file, and do not run anything.

Your turn:
Find the three worst names in one of your first programs.

Start with calc_before.py, and clean it. calc.py is the clean one.

The finished programs are calc_before.py and calc.py in this folder.
```

## Lecture 2: Reviewing a Function

```text
1. late_fee.py (Ask mode):
The rule for late_fee.py in our library is: the first 7 days are free, every day after that costs 0.50, members pay half, and nobody pays more than 10. Review late_fee.py like a strict but friendly colleague. The most important thing first. For each point: the line, the problem, and why it matters, in one short sentence. At most four points. No new code. Do not create a file, and do not run anything.

2. late_fee.py (Agent mode):
Correct late_fee.py so that it follows the rule. member becomes True or False. Print it for 5 days, 10 days, and 10 days as a member. No type hints, no docstrings, no comments.

3. The next step (Ask mode):
I asked only: review my code. I got 15 points, and most of them are about spaces. How do I ask better? One example prompt, at most two sentences. Do not create a file, and do not run anything.

4. The next step (Ask mode):
Copilot suggests in a review to replace my simple if by a dictionary with lambda functions. Do I have to accept every suggestion? Two short sentences. Do not create a file, and do not run anything.

Copilot trick, ask for the proof (Ask mode):
Show me one input for the old late_fee.py that crashes it, and one that gives a wrong result. For both, what comes out, and what is right. A small table, no other text. Do not create a file, and do not run anything.

Without Copilot. Type crash.py yourself, and run it:
from late_fee_before import late_fee

print(late_fee(5, "no"))

Your turn:
The rule in two sentences, and a strict but friendly review.

late_fee_before.py is the old program. crash.py crashes on purpose, it is the proof from the review.

The finished programs are late_fee_before.py, late_fee.py and crash.py in this folder.
```

## Lecture 3: Splitting a Long Function

```text
1. party.py (Ask mode):
Do not change party.py yet. Which jobs does the function plan_party do? One short line for each job, with the line numbers. Do not create a file, and do not run anything.

2. The next step (Agent mode):
Split plan_party into small functions, one for each job: count_guests, food_for, cost_of, and plan_party, which calls them and prints. The output must stay exactly the same. No type hints, no docstrings, no comments.

3. The next step (Ask mode):
After splitting, I have functions with only one line, like def add_one(x): return x + 1. Is that too much? Two short sentences. Do not create a file, and do not run anything.

4. The next step (Ask mode):
Here are the names of my functions: calculate_and_print, load_or_create_and_save, count_guests. Which ones do more than one job? One short line for each. Do not create a file, and do not run anything.

5. party_before.py (Ask mode):
How can I check that the output is really the same before and after the change, on Windows with PowerShell? The old file is party_before.py. Do not create a file, and do not run anything.

Your turn:
Ask for the jobs of your longest function, and split it.

party_before.py is the long function.

The finished programs are party_before.py and party.py in this folder.
```

## Lecture 4: Checking Your Coding Rules

```text
1. instructions.md (Agent mode):
Write the file .github/copilot-instructions.md for my small Python project. My rules: names are whole English words, functions do one job and are at most 15 lines long, money is always Decimal, no print inside of functions that calculate, and every error message says what the user can do. Short bullet points, at most 10 lines.

2. tip.py (Agent mode):
Create tip.py. The function tip_for takes the amount of a restaurant bill and a percent number, and returns the tip, rounded to 2 decimals. It raises ValueError if the amount is negative. Print the tip for a bill of 48.50 with 10 percent. No type hints, no docstrings, no comments.

3. The next step (Ask mode):
I call print(tip_for(48.5, 10)), and get AttributeError: 'float' object has no attribute 'quantize'. Why? One or two short sentences for a beginner, and the corrected line. Do not create a file, and do not run anything.

Copilot trick, let it check your rules (Ask mode):
One of my rules is: write good code. Why does this rule not help Copilot? One short sentence, and a better rule. Do not create a file, and do not run anything.

Your turn:
Five rules for your project, and one small function.

Put copilot-instructions.md into the folder .github of your own project. The name of this folder starts with a point.

The finished programs are copilot-instructions.md and tip.py in this folder.
```

## Lecture 5: Clean Format with Ruff

```text
1. The next step (Ask mode):
Ruff says: F841 Local variable `l` is assigned to but never used. What does it mean, and is it a mistake? One or two short sentences for a beginner. Do not create a file, and do not run anything.

2. pyproject.toml (Agent mode):
Write the part for Ruff in my pyproject.toml: lines with at most 100 letters, and besides the normal rules also sort the imports and find code that could be simpler. Only the toml.

3. The next step (Ask mode):
I wrote # noqa behind every line with a Ruff message. Now Ruff is quiet. Is that a good idea? One or two short sentences for a beginner. Do not create a file, and do not run anything.

Copilot trick, know the difference (Ask mode):
Ruff finds unused imports and long lines. What does Ruff not find, but a code review does? Three points, at most eight words each. Do not create a file, and do not run anything.

Your turn:
Ruff check on your oldest program: how many points?.

Install Ruff first: pip install ruff
Then: ruff check messy_before.py, ruff check --fix messy_before.py, ruff format messy_before.py

The finished programs are messy_before.py, messy.py and pyproject.toml in this folder.
```

## Lecture 6: Writing Documentation

```text
1. The next step (Agent mode):
Add a docstring to parcel_price in the Google style, with Args, Returns, Raises and one Example. Change no code.

2. README.md (Agent mode):
Write a README.md for the program parcel.py. What it does, how to start it, and one example with its output: parcel_price(1.5) gives 4.5, and parcel_price(12, express=True) gives 17.9. At most 15 lines.

3. The next step (Ask mode):
My line is count = count + 1  # adds 1 to count. Why is this comment bad? One short sentence, and an example of a useful comment for the same line. Do not create a file, and do not run anything.

Copilot trick, let it play the new colleague (Ask mode):
A new colleague reads parcel.py for the first time. Which three questions will she have, that the code does not answer? One short line each. Do not create a file, and do not run anything.

Your turn:
A docstring with an example, then break it on purpose.

Check the example in the docstring: python -m doctest parcel.py
In your own project, call parcel_README.md just README.md.

The finished programs are parcel_before.py, parcel.py, use_parcel.py and parcel_README.md in this folder.
```

## Lecture 7: Case Study: Old Code

```text
1. old_shop.py (Ask mode):
Nobody knows what old_shop.py does. Explain it in at most five short lines, and say which things you can only guess. Do not create a file, and do not run anything.

2. old_shop.py (Agent mode):
B means a broken package, S means sale, and N means normal. Now clean old_shop.py: clear names, a dictionary for the factors, and three functions: total_per_customer, best_customer and make_report. The output must stay exactly the same. No type hints, no docstrings, no comments.

3. old_shop.py (Ask mode):
If the code in a line is X, old_shop.py takes the normal price and says nothing. Should I change that now, while I am cleaning? One or two short sentences for a beginner. Do not create a file, and do not run anything.

Copilot trick, the next three steps (Ask mode):
old_shop.py is clean now. What should be the next three improvements? One short line each, the most important first. Do not create a file, and do not run anything.

Your turn:
What does your oldest program do? Then open it.

old_shop_before.py is the old program. Both give the same output.

The finished programs are old_shop_before.py and old_shop.py in this folder.
```
