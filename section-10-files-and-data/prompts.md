# Files and Data: Copilot prompts

Copy a prompt, and paste it into the Copilot chat. Copilot can answer a little differently each time.

## Lecture 1: Introduction

```text
1. visitors.py (Agent mode):
Create visitors.py. It counts the visitors of a small shop, and it must not forget the number when the program ends. The number is saved in the file visitors.txt. If the file is not there, start with 0. Add 1, save it, and print a line like Visitor number 3. Use Path from pathlib with read_text and write_text, and no functions. Keep it short and simple for a beginner, no type hints, no docstrings and no comments. Do not run it.

2. visitors.py (Ask mode). First type next_visitor.py yourself:
from pathlib import Path

count = Path("visitors.txt").read_text()
count = count + 1
print(count)

Then ask:
In my visitors.py, count = Path("visitors.txt").read_text(), and the next line is count = count + 1. I get TypeError: can only concatenate str (not "int") to str. But there is a number in the file. Why? Explain it in one or two short sentences for a beginner, and show me the corrected line. Do not change any file, and do not run anything.

3. The next step (Ask mode):
I have four things to save: a diary, a table with 500 orders, the settings of my program, and a list of books where every book has a title and several authors. Which file type fits, txt, csv, json or yaml? Make a small table with the thing, the file type, and the reason in at most five words. No other text. Do not create a file, and do not run anything.

Copilot trick, show it three lines (Ask mode):
The first three lines of my file runs.txt are:
Monday;5.2 km;31 min
Wednesday;4.8 km;29 min
Saturday;10.1 km;64 min
Write only the lines of Python that read this file and print the total of the kilometers. At most six lines, no explanation. Do not create a file, and do not run anything.

Your turn:
A program that counts your glasses of water in a file.

The finished programs are clicker.py, visitors.py, next_visitor.py, kilometers.py and runs.txt in this folder.
```

## Lecture 2: Reading and Writing Files

```text
1. diary.py (Agent mode):
Create diary.py. It asks Your diary: with input, and adds the text as a new line at the end of diary.txt. Then it reads the file, and prints every line with a number in front, like 1. I saw a fox. Use with open and encoding utf-8, and no functions. Keep it short and simple for a beginner, no type hints, no docstrings and no comments. Do not run it.

2. find_word.py (Agent mode):
Create find_word.py. The function find_word takes a file name and a word, and returns a list of all lines of the file with this word in it, big or small letters do not matter. Print the lines of diary.txt with the word fox, and how many there are. Keep it short and simple for a beginner, no type hints, no docstrings and no comments. Do not run it.

3. diary.py (Ask mode):
My diary.py worked for a week. Then I changed one letter: with open("diary.txt", "w", encoding="utf-8") as file. Now only the last sentence is in my file, and everything else is gone. Why? Explain it in one or two short sentences for a beginner, and show me the corrected line. Do not change any file, and do not run anything.

4. The next step (Ask mode):
In my diary, I write file.write(text) for every sentence. In the file, all sentences are in one long line: I saw a fox.It rained all day. Why? Explain it in one or two short sentences for a beginner, and show me the corrected line. Do not change any file, and do not run anything.

Copilot trick, let it make ugly test files (Agent mode):
Make a small text file for testing my diary programs, with the name test_diary.txt. Six lines. It should have an empty line, a line with only spaces, a very long line, a line with the letters é and ü, and the word FOX in big letters. Do not run anything.

Your turn:
A shopping list in a file: every thing on a new line.

find_word.py needs the file diary.txt. Start diary.py first, it makes the file.

The finished programs are diary.py, find_word.py and test_diary.txt in this folder.
```

## Lecture 3: File Paths

```text
1. photos.py (Agent mode):
Create photos.py. Next to the program is the folder photos. The program prints the name and the size in bytes of every jpg file in it, sorted by name, and at the end how many there are. Use Path from pathlib, and start from the folder of the program with __file__. No functions. Keep it short and simple for a beginner, no type hints, no docstrings and no comments. Do not run it.

2. tidy.py (Agent mode):
Create tidy.py. Next to the program is the folder downloads with files like song.mp3, trip.jpg and bill.pdf. The program moves every file into a folder for its type: downloads/mp3, downloads/jpg and so on. It makes a folder if it is not there, and prints a line like song.mp3 -> mp3. Use Path from pathlib, start from the folder of the program with __file__, and sort the files by name. No functions. Keep it short and simple for a beginner, no type hints, no docstrings and no comments. Do not run it.

Copilot trick, ask for a dry run (Agent mode):
Change tidy.py. At the top, there is a line dry_run = True. If it is True, the program only prints what it would do, and does not create a folder or move a file. If it is False, it works as before. Change nothing else. Do not run it.

3. The next step (Ask mode). First type trips.py yourself:
from pathlib import Path

folder = Path("C:\new\trips")
print(folder)

Then ask:
On Windows, I write folder = Path("C:\new\trips"), and print(folder.exists()) says False. But the folder is there. When I print the path, it is broken into two lines. Why? Explain it in one or two short sentences for a beginner, and show me the corrected line. Do not change any file, and do not run anything.

4. notes.txt (Ask mode). First type notes.py yourself:
from pathlib import Path

text = Path("notes.txt").read_text()
print(text)

Then ask:
My program has the line text = Path("notes.txt").read_text(). In PyCharm it works. But when I start it in the terminal from another folder, I get FileNotFoundError: No such file or directory: 'notes.txt'. The file is next to the program. Why? Explain it in one or two short sentences for a beginner, and show me the corrected line. Do not change any file, and do not run anything.

Your turn:
The biggest file in your downloads folder: name and size.

photos.py needs a folder photos, and tidy.py needs a folder downloads, next to the program. Put some files into them.

The finished programs are photos.py, tidy.py, trips.py, notes.py and notes.txt in this folder.
```

## Lecture 4: CSV Files

```text
1. orders_total.py (Agent mode):
Create orders_total.py. The file orders.csv has the columns customer, product, count and price. Read it with csv.DictReader. Print a line for every order like Emma: 2 x lamp = 50.00, and at the end the total. No functions. Use with open, newline="" and encoding utf-8. Keep it short and simple for a beginner, no type hints, no docstrings and no comments. Do not run it.

2. big_orders.py (Agent mode):
Create big_orders.py. It reads orders.csv with csv.DictReader, and writes only the orders with count times price of 100 or more into big_orders.csv, with the same columns, with csv.DictWriter. At the end, it prints how many orders it saved. No functions. Use newline="" and encoding utf-8. Keep it short and simple for a beginner, no type hints, no docstrings and no comments. Do not run it.

3. orders.csv (Ask mode). First type prices.py yourself:
import csv

total = 0
with open("orders.csv", newline="", encoding="utf-8") as file:
    for row in csv.DictReader(file):
        total = total + row["price"]
print(total)

Then ask:
I read orders.csv with csv.DictReader. total = 0, and in the loop total = total + row["price"]. I get TypeError: unsupported operand type(s) for +: 'int' and 'str'. But there are only numbers in this column. Why? Explain it in one or two short sentences for a beginner, and show me the corrected line. Do not change any file, and do not run anything.

4. orders.csv (Ask mode). First type friend_orders.py yourself:
import csv

with open("friend.csv", newline="", encoding="utf-8") as file:
    for row in csv.DictReader(file):
        print(row["customer"])

Then ask:
A friend sends me his orders.csv from Excel. The first line is customer;product;count;price. My program uses csv.DictReader(file), and I get KeyError: 'customer'. But the column is there. Why? Explain it in one or two short sentences for a beginner, and show me the corrected line. Do not change any file, and do not run anything.

Copilot trick, let it look for bad rows (Ask mode):
Look at this csv file, and tell me which rows can break my program, and why. Make a small table with the line number and the problem, no other text. Do not create a file, and do not run anything.
customer,product,count,price
Emma,lamp,2,25.00
Jack,chair,,40.00
Olivia,desk,1,"120,00"
Jack,chair,1,40.00
Lily,shelf,-3,30.00
Grace,sofa,one,300.00

Your turn:
A csv with your movies: print the ones with 8 points or more.

The finished programs are orders_total.py, big_orders.py, orders.csv, prices.py, friend_orders.py and friend.csv in this folder.
```

## Lecture 5: JSON Files

```text
1. recipe.py (Agent mode):
Create recipe.py. The file recipe.json has a name, a number servings, and a list ingredients, where every ingredient has a name, an amount and a unit. Read it with json.load. Print the name, and then every ingredient for 6 people, like 300 g flour. No functions. Use with open and encoding utf-8. Keep it short and simple for a beginner, no type hints, no docstrings and no comments. Do not run it.

2. reading_list.py (Agent mode):
Create reading_list.py. It asks Which book? with input, and adds a dictionary with the title and "read": False to the list in books.json. If the file is not there, it starts with an empty list. Save it with json.dump and indent 2, and print how many books are in the list. Use Path from pathlib to look if the file is there. No functions. Keep it short and simple for a beginner, no type hints, no docstrings and no comments. Do not run it.

3. The next step (Ask mode). First type person.py yourself:
import json

with open("person.json", encoding="utf-8") as file:
    person = json.load(file)
print(person["name"])

Then ask:
I wrote a file by hand: {'name': 'Oliver', 'age': 31}. When I read it with json.load, I get json.decoder.JSONDecodeError: Expecting property name enclosed in double quotes: line 1 column 2 (char 1). Why? Explain it in one or two short sentences for a beginner, and show me the corrected line. Do not change any file, and do not run anything.

4. The next step (Ask mode). First type scores.py yourself:
import json

scores = {1: "Emma", 2: "Jack"}
with open("scores.json", "w") as file:
    json.dump(scores, file)

with open("scores.json") as file:
    scores = json.load(file)
print(scores[1])

Then ask:
I save scores = {1: "Emma", 2: "Jack"} with json.dump, and I read it again with json.load. Then scores[1] gives me KeyError: 1. Why? Explain it in one or two short sentences for a beginner, and show me the corrected line. Do not change any file, and do not run anything.

Copilot trick, ask for the way to a value (Ask mode):
This is an answer from a weather service. Show me, for each value, how I get it from the variable data: the city, the temperature, and the second warning. Only the three lines of Python. Do not create a file, and do not run anything.
{"place": {"city": "Oslo", "country": "Norway"}, "now": {"temperature": -4, "wind": 12}, "warnings": [{"text": "ice"}, {"text": "storm"}]}

Your turn:
The reading list: a title that is there already is set to read.

The finished programs are recipe.py, recipe.json, reading_list.py, person.py, person.json and scores.py in this folder.
```

## Lecture 6: YAML Files

```text
1. cafe.py (Agent mode):
Create settings.yaml for a small coffee shop program. It has the name Corner Cafe, open is true, max_guests is 24, the opening hours with from and to, 8 and 18, and a list of three drinks. Put one short comment above max_guests. And create cafe.py. It reads the file with yaml.safe_load, and prints the name, how many guests there can be, and the drinks. No functions. Keep it short and simple for a beginner, no type hints, no docstrings and no comments. Do not run it.

2. cafe.py (Agent mode):
Change cafe.py. Before it prints, it checks the settings: name must be there, and max_guests must be a whole number bigger than 0. If something is wrong, print one clear line that says what is wrong, and stop. Change only cafe.py. Do not run it.

3. The next step (Ask mode). First type delivery.py yourself:
import yaml

with open("delivery.yaml") as file:
    delivery = yaml.safe_load(file)
print(delivery["countries"])
print(delivery["open_at"])

Then ask:
In my settings.yaml, there is a list of countries for delivery: se, dk, no. When I read it with yaml.safe_load, I get ['se', 'dk', False]. Where is Norway? Why? Explain it in one or two short sentences for a beginner, and show me the corrected line. Do not change any file, and do not run anything.

4. The next step (Ask mode):
In my settings.yaml, I wrote open_at: 18:30. When I read it with yaml.safe_load, I get the number 1110. Why? Explain it in one or two short sentences for a beginner, and show me the corrected line. Do not change any file, and do not run anything.

Copilot trick, let it translate, and explain (Ask mode):
Turn this JSON into YAML, and add one short comment for every setting that explains it. Only the YAML. Do not create a file, and do not run anything.
{"theme": "dark", "autosave_minutes": 5, "backup": {"on": true, "keep": 3}}

Your turn:
A quiz.yaml with a title and three players: greet every player.

Install the library first, in your virtual environment: pip install pyyaml

The finished programs are cafe.py, settings.yaml, delivery.py, delivery.yaml and editor.yaml in this folder.
```

## Lecture 7: Dates and Times

```text
1. countdown.py (Agent mode):
Create countdown.py. It prints today's date like 30 December 2026, and how many days it is until the 1 July 2027. Then it prints which day of the week the 1 July is. Use date from datetime, and no functions. Keep it short and simple for a beginner, no type hints, no docstrings and no comments. Do not run it.

2. parking.py (Agent mode):
Create parking.py. A car comes at "2026-12-30 09:40" and leaves at "2026-12-30 12:05". Read both texts with datetime.strptime. Print how long the car was there, like 2 hours 25 minutes, and the price. Every started hour costs 3 euros. No functions. Keep it short and simple for a beginner, no type hints, no docstrings and no comments. Do not run it.

3. The next step (Ask mode). First type party_day.py yourself:
from datetime import datetime

day = datetime.strptime("24/12/2026", "%m/%d/%Y")
print(day)

Then ask:
I read a date with datetime.strptime("24/12/2026", "%m/%d/%Y"), and I get ValueError: time data '24/12/2026' does not match format '%m/%d/%Y'. Why? Explain it in one or two short sentences for a beginner, and show me the corrected line. Do not change any file, and do not run anything.

4. The next step (Ask mode). First type sort_dates.py yourself:
from datetime import datetime

dates = ["5.3.2026", "12.1.2026", "20.2.2026", "1.4.2026"]
print(sorted(dates))

Then ask:
I sort dates that are texts: dates = ["5.3.2026", "12.1.2026", "20.2.2026"], and sorted(dates) gives me ['12.1.2026', '20.2.2026', '5.3.2026']. March comes last, that is right, but with 1.4.2026 the order is wrong. Why? Explain it in one or two short sentences for a beginner, and show me the corrected line. Do not change any file, and do not run anything.

Copilot trick, never learn these percent codes (Ask mode):
Give me the format for strptime for each of these texts. Make a small table with the text and the format, no other text. Do not create a file, and do not run anything.
2026-12-30
30.12.2026 18:05
Dec 30, 2026
6:45 PM
Wednesday, 30 December 2026

Your turn:
Your birthday: how many days old, and which weekday.

The finished programs are countdown.py, parking.py, party_day.py and sort_dates.py in this folder.
```

## Lecture 8: Generators for Big Files

```text
1. temperatures.py (Agent mode):
Create temperatures.py. The file temperatures.txt has one number per line, and it is very big. The function numbers takes a file name, and gives the numbers as float, one by one, with yield. The program prints the highest number. Use with open and encoding utf-8. Keep it short and simple for a beginner, no type hints, no docstrings and no comments. Do not run it.

2. compare_memory.py (Agent mode):
Create compare_memory.py. It makes the numbers from 0 to 999999 two times and adds them with sum: once as a list, once with a generator expression. It measures the biggest memory for each one with tracemalloc, and prints both sums and the memory in kilobytes without decimals. Keep it short and simple for a beginner, no type hints, no docstrings and no comments. Do not run it. Give every number a short label.

3. The next step (Ask mode). First type double.py yourself:
numbers = (n * 2 for n in range(5))
print(sum(numbers))
print(max(numbers))

Then ask:
numbers = (n * 2 for n in range(5)). print(sum(numbers)) prints 20, and then print(max(numbers)) gives me ValueError: max() iterable argument is empty. Why? Explain it in one or two short sentences for a beginner, and show me the corrected line. Do not change any file, and do not run anything.

4. The next step (Ask mode). First type loud_words.py yourself:
words = (word.upper() for word in ["tea", "milk", "sugar"])
print(words[0])

Then ask:
With words = (word.upper() for word in ["tea", "milk", "sugar"]), I write print(words[0]), and I get TypeError: 'generator' object is not subscriptable. Why? Explain it in one or two short sentences for a beginner, and show me the corrected line. Do not change any file, and do not run anything.

Copilot trick, will it still work with 20 gigabytes? (Ask mode):
Will this program still work with a log file of 20 gigabytes on a normal laptop? Say yes or no, tell me the one line that is the problem, and show me the better version. Keep it short. Do not create a file, and do not run anything.
lines = open("server.log").readlines()
errors = 0
for line in lines:
    if "ERROR" in line:
        errors += 1
print(errors)

Your turn:
A generator that gives only the lines that are not empty.

The finished programs are temperatures.py, temperatures.txt, compare_memory.py, double.py, loud_words.py, count_errors.py and server.log in this folder.
```

## Lecture 9: Case Study: Sales Report

```text
1. read_sales.py (Agent mode):
Step 1. Create read_sales.py. The function read_sales takes a file name, reads a csv file with the columns date, product, count and price, and returns two lists: good rows and bad rows. In a good row, count is an int and price is a float. A row is bad if count or price is not a number, or if count is not bigger than 0. A bad row is a tuple with the line number in the file and the row. Do not print anything. Keep it short and simple for a beginner, no type hints, no docstrings and no comments. Do not run it.

2. report.py (Agent mode). First type try_read.py yourself:
from read_sales import read_sales

good, bad = read_sales("sales.csv")
print(len(good), "good rows")
print(len(bad), "bad rows")
print(bad[0])

Then ask:
Step 2. Create report.py. It uses read_sales from read_sales.py with the file sales.csv. The function make_report takes the good rows, and returns a dictionary with the total, the number of sales, the total for each product with the best one first, and the best day. Print the report in clear lines, and at the end the bad rows with their line number. Round money to 2 decimals. Keep it short and simple for a beginner, no type hints, no docstrings and no comments. Do not run it.

3. report.py (Agent mode):
Step 3. Change report.py. It also saves the report in report.json with indent 2, and the good rows are not in it. And it prints today's date in the first line, like Sales report, 30 December 2026. Change only report.py. Do not run it.

4. sales.csv (Ask mode):
My shop has 40 sales, but the report shows only 7. sales.csv has the lines, and there is no error message. What can I check? Give me three short checks for a beginner, one line each. Do not change any file, and do not run anything.

Copilot trick, what would the owner ask next? (Ask mode):
Look at report.json and report.py. What would the owner of a small shop ask next? Give me three short questions that this data can answer, and one that it cannot answer. No code. Do not change any file, and do not run anything.

Your turn:
Two sales files: which product sells better this week?.

The finished programs are read_sales.py, try_read.py, report.py and sales.csv in this folder.
```
