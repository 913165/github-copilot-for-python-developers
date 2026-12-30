# Modules and Projects: Copilot prompts

Copy a prompt, and paste it into the Copilot chat. Copilot can answer a little differently each time.

## Lecture 1: Introduction

```text
1. lucky_draw.py (Agent mode):
Create lucky_draw.py. The guests of a party are Emma, Jack, Olivia, Lily and Noah. With the module random, print one winner, two different helpers, and a table number from 1 to 12. Keep it short and simple for a beginner, no functions and no comments.

2. holidays.py (Agent mode):
Create holidays.py in the same style. With the module calendar, print the calendar of February 2028, then print if 2028 is a leap year, and then the name of the weekday of 14 February 2028. Import only the things that you need from the module, with from.

3. random.py (Ask mode). First type random.py yourself:
import random

print(random.randint(1, 6))

Then ask:
My program is called random.py. It has import random, and then print(random.randint(1, 6)). I get AttributeError: module 'random' has no attribute 'randint' (consider renaming 'random.py' since it has the same name as the standard library module named 'random'). Why? Explain it in one or two short sentences for a beginner, and tell me what to do. Do not create a file.

4. averages.py (Ask mode). First type averages.py yourself:
import statistics

prices = [4, 5, 5, 6, 40]
print(mean(prices))

Then ask:
My program averages.py has the prices 4, 5, 5, 6 and 40, and then print(mean(prices)). I get NameError: name 'mean' is not defined. But there is import statistics in the first line. Why? Explain it in one or two short sentences for a beginner, and show me the two correct ways. Do not create a file.

Copilot trick, is there already a module for this? (Ask mode):
I want to write these five things myself: a random password, the days between two dates, a copy of a folder, the most common word in a text, and a progress line for a long job. For which of them does Python already have a module, without installing anything? One short line for each: the thing, the module, and the function. Do not create a file.

Your turn:
A program that chooses your dinner, with random.

The finished programs are lucky_draw.py, holidays.py, dice_roll.py and averages.py in this folder.
```

## Lecture 2: Modules and Imports

```text
1. shop.py (Agent mode):
Create shop.py. PRICES is a dictionary with tea 3, coffee 4 and cake 5. The function total takes a list of items, and returns the sum of the prices. The function discount takes an amount, and takes 10 percent off, if it is 10 or more. The function receipt prints every item with its price, and then the total with the discount, like Total: 10.8. Call receipt with tea, coffee and cake. Keep it short and simple for a beginner, no type hints, no docstrings and no comments.

2. shop.py (Agent mode):
shop.py gets too long. Move PRICES, total and discount into a new file prices.py, and import them in shop.py. The output must stay the same. Change nothing else.

Without Copilot. Type greetings.py yourself, and run it:
def hello(name):
    return f"Hello {name}"

print(hello("Test"))

3. greetings.py (Ask mode). First type party.py yourself:
from greetings import hello

print(hello("Emma"))

Then ask:
My module greetings.py has a function hello(name), and in the last line print(hello("Test")). My program party.py has from greetings import hello, and prints hello("Emma"). When I run party.py, I also see Hello Test. Why? Explain it in one or two short sentences for a beginner, and show me the corrected last lines of greetings.py. Do not create a file.

Without Copilot. Type kitchen.py yourself, and run it:
from menu import DISHES

def cook(dish):
    if dish in DISHES:
        print("I cook", dish)

4. menu.py (Agent mode). First type menu.py yourself:
from kitchen import cook

DISHES = ["soup", "pasta"]

cook("soup")

Then ask:
My program menu.py has from kitchen import cook, then DISHES = ["soup", "pasta"], and then cook("soup"). My module kitchen.py has from menu import DISHES, and a function cook(dish), which looks into DISHES. I get ImportError: cannot import name 'cook' from 'kitchen'. Why? Explain it in one or two short sentences for a beginner, and tell me the best small change. Do not run anything, and do not create a file.

Copilot trick, ask for the plan of the files (Ask mode):
Look at shop.py and prices.py. Next, the shop gets customers with a name, orders with a date, and a nicely printed bill. Which files would you make, and what goes into each one? One short line for each file, no code. Do not change any file.

Your turn:
Split your quiz game or the gym: the output stays the same.

The finished programs are shop.py, prices.py, greetings.py, party.py, menu.py and kitchen.py in this folder.
```

## Lecture 3: Packages and Clean Projects

```text
1. __init__.py (Agent mode):
Create a small package in the folder bakery, with an empty __init__.py, recipes.py and orders.py, and a main.py next to the folder. In recipes.py, FLOUR is a dictionary with the grams of flour: bread 500, roll 80 and cake 300, and the function flour_for takes a product and a count, and returns the grams. In orders.py, the function total_flour takes an order like {"bread": 2, "roll": 10}, and returns the grams for all of it. It imports flour_for with a dot, from .recipes. main.py prints a line like Flour: 1800 grams for this order. Keep it short and simple for a beginner, no type hints, no docstrings and no comments.

2. bakery/__init__.py (Agent mode):
Make the package easier to use. Import total_flour in bakery/__init__.py, so that main.py can write from bakery import total_flour. Change only these two files.

3. bakery/orders.py (Ask mode):
In my bakery/orders.py, I wrote from recipes import flour_for, without the dot. When I run main.py, I get ModuleNotFoundError: No module named 'recipes'. But the file is in the same folder. Why? Explain it in one or two short sentences for a beginner, and show me the corrected line. Do not change any file.

4. bakery/orders.py (Ask mode):
I open bakery/orders.py, and click Run on this file. I get ImportError: attempted relative import with no known parent package. With main.py it works. Why? Explain it in one or two short sentences for a beginner, and tell me what to do. Do not change any file.

Copilot trick, ask for a tree (Ask mode):
My bakery program will get bigger: customers, a file with the orders, tests, and a readme. Draw the folders and files as a tree, with a very short comment for each line. At most twelve lines. No code. Do not create or change any file.

Your turn:
Prices.py in the bakery: main also prints the price.

The finished programs are main.py, bakery/__init__.py, bakery/orders.py and bakery/recipes.py in this folder.
```

## Lecture 4: Virtual Environments

```text
1. where_am_i.py (Agent mode):
Create where_am_i.py. With the module sys, print the path of the Python that runs this program, then the folder of the environment, and then True if it is a virtual environment. Three print lines with a short label. Keep it simple for a beginner, no functions and no comments.

2. The next step (Agent mode):
On Windows, I type .venv\Scripts\activate in PowerShell, and I get: Activate.ps1 cannot be loaded because running scripts is disabled on this system. Why? Explain it in one or two short sentences for a beginner, and show me the safest command that changes it only for my own user. Do not run anything, and do not create a file.

3. The next step (Agent mode):
I installed the library rich in the terminal, and it said Successfully installed. But in PyCharm, my program says ModuleNotFoundError: No module named 'rich'. In front of my line in the terminal, there is no (.venv). Why? Explain it in one or two short sentences for a beginner, and show me the two commands for Windows. Do not run anything, and do not create a file.

Copilot trick, do not repair it, make a new one (Agent mode):
My virtual environment .venv is broken. I am on Windows with PowerShell, and I have a requirements.txt. Give me the four commands: delete the folder, make it new, activate it, and install everything again. A very short comment for each line. Do not run anything, and do not create a file.

Your turn:
Run where_am_i.py in two projects: is the path different?.

Works in PowerShell on Windows. The commands are of this lecture.

The finished program is where_am_i.py in this folder.
```

## Lecture 5: Installing Libraries with pip

```text
1. menu_table.py (Agent mode):
Create menu_table.py. With the library rich, print a table with the title Cafe Menu and the columns Drink and Price: Tea 3, Coffee 4, Hot chocolate 5. The prices are on the right side. Keep it short and simple for a beginner, no functions and no comments.

2. to_do.py (Agent mode):
Create to_do.py in the same style. With rich, print three lines of a to-do list with colors: Buy milk is done, in green, with a check mark, Call Emma is open, in yellow, and Pay the rent is late, in bold red. Use print from rich. Do not run it.

3. The next step (Agent mode):
I type pip install ritch, and I get: ERROR: Could not find a version that satisfies the requirement ritch (from versions: none). ERROR: No matching distribution found for ritch. Why? Explain it in one or two short sentences for a beginner, and show me the correct command. Do not run anything, and do not create a file.

Copilot trick, ask for the library, and how to check it (Agent mode):
I want to read Excel files in Python. Which library do most people use? And how do I check on pypi.org in one minute, that it is the right one, and not a fake? One line for the library, and three short points for the check. Do not run anything, and do not create a file.

Your turn:
Print your timetable for the week with rich, and write requirements.txt.

Install the library first, in your virtual environment: pip install rich

The finished programs are menu_table.py, to_do.py and requirements.txt in this folder.
```

## Lecture 6: Faster Setup with uv

```text
1. main.py (Agent mode):
Create main.py for my project cafe_app. With the library rich, print a panel with the title Today, and the text Coffee and cake for 7. Under it, print a line with Open until 18:00 in green. Keep it short and simple for a beginner, no functions and no comments. Do not run it.

2. main.py (Agent mode):
I made a project with uv, and uv add rich was fine. uv run main.py works. But python main.py says ModuleNotFoundError: No module named 'rich'. Why? Explain it in one or two short sentences for a beginner, and tell me what to do. Do not run anything, and do not create a file.

3. pyproject.toml (Agent mode):
I type uv add rich, and I get: error: No `pyproject.toml` found in current directory or any parent directory. Why? Explain it in one or two short sentences for a beginner, and show me the commands that I need on Windows, my project is the folder cafe_app. Do not run anything, and do not create a file.

Copilot trick, ask for a translation (Agent mode):
I know these commands: python -m venv .venv, pip install rich, pip install -r requirements.txt, pip uninstall rich, and python main.py. Make a small table for a beginner, with my old command and the uv command. No other text. Do not run anything, and do not create a file.

Your turn:
A new project with uv and rich: your name in a panel.

Install uv one time: pip install uv
New project: uv init cafe_app
Library: uv add rich
Start: uv run main.py
The program main.py is in the folder cafe_app.

The finished program is cafe_app/main.py in this folder.
```

## Lecture 7: Saving Your Code with Git

```text
1. password.txt (Agent mode):
Create .gitignore for a small Python project in PyCharm. Git must leave out the folders .venv, __pycache__ and .idea, and the file password.txt. Only these four lines, no comments.

2. water.py (Agent mode):
Create water.py. A function drink takes a number of glasses, and returns a text: Drink more, if it is less than 6, and Well done, if not. Print it for 3 and for 8. Keep it short and simple for a beginner, no type hints, no docstrings and no comments.

3. water.py (Agent mode):
I changed water.py, and I type git commit -m "Change the limit". Git says: no changes added to commit (use "git add" and/or "git commit -a"). Why? Explain it in one or two short sentences for a beginner, and show me the commands. Do not run anything, and do not create a file.

4. password.txt (Agent mode):
I committed password.txt by mistake. Then I wrote it into .gitignore, but Git still shows every change of this file. Why? Explain it in one or two short sentences for a beginner, and show me the commands. I want to keep the file on my computer. Is there anything else that I should do? Do not run anything, and do not create a file.

Copilot trick, let Copilot write the commit message (Agent mode):
Write a commit message for this change in water.py: the limit was 6 glasses, now it is 8, and the text Well done is now Well done, that is enough. One short title with at most 50 letters, and one line that says why: my doctor told me 8. Do not run anything.

Your turn:
A .gitignore, your first commit, a change, diff and restore.

The commands of this lecture: git init, git status, git add ., git commit -m "...", git diff, git log --oneline, git restore water.py

The finished program is water.py in this folder.
```
