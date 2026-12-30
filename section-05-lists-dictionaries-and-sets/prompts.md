# Lists, Dictionaries and Sets: Copilot prompts

Copy a prompt, and paste it into the Copilot chat. Copilot can answer a little differently each time.

## Lecture 1: Introduction

```text
1. Olivia's trip, all four collections (Agent mode):
Create trip.py. Olivia plans a trip. Store the cities Rome, Paris and Lisbon in a list, the start date 12, 6, 2027 in a tuple, the costs flight 240, hotel 380 and food 150 in a dictionary, and the languages Italian, French, Portuguese and French again in a set. Print each one in its own line with its name in front, like Cities: and then the list. Then print the first city, the price of the hotel and how many languages she needs. Keep it short and simple for a beginner, no functions, no input and no comments.

2. The trip changes, in the same chat:
Create trip_changes.py with the same four collections and the same names as in trip.py. Then change them: add Madrid to the cities, set the food to 180, add a taxi for 60 to the costs, and add Spanish and Italian to the languages. The start date stays the same. At the end print each one in its own line with its name in front, and then the sum of all costs. Keep it short and simple for a beginner, no functions, no input and no comments.

3. A tuple can't change (Ask mode). First type new_date.py yourself:
start_date = (12, 6, 2027)
start_date[0] = 15

Then ask:
My program new_date.py has two lines: start_date = (12, 6, 2027) and then start_date[0] = 15. I get TypeError: 'tuple' object does not support item assignment. Why? Explain it in one or two short sentences for a beginner, and show me the corrected lines. Do not create a file.

4. The empty set (Ask mode). First type countries.py yourself:
countries = {}
countries.add("Italy")
print(countries)

Then ask:
My program countries.py has three lines: countries = {}, then countries.add("Italy"), then print(countries). I want an empty set, but I get AttributeError: 'dict' object has no attribute 'add'. Why? Explain it in one or two short sentences for a beginner, and show me the corrected line. Do not create a file.

Copilot trick, let Copilot choose (Ask mode):
I want to store four things in Python: my playlist in the right order, the birthday of my son, the phone numbers of my friends, and the countries I have visited, each one only once. Which one fits: list, tuple, dictionary or set? Answer with a small table: what, collection, and why in a few words. Do not create a file.

Your turn:
Write a small program about yourself: your three favorite films in a list, your birthday in a tuple, the ages of your family in a dictionary, and the countries you have visited in a set.

A set has no order, so your languages can come in a different order than here.

The finished programs are trip.py, trip_changes.py, new_date.py and countries.py in this folder.
```

## Lecture 2: Lists

```text
1. The waiting room (Agent mode):
Create waiting_room.py. Three patients are waiting at the doctor: Emma, Jack and Olivia. Store them in a list called patients, and print the list after every change. Oscar comes and waits at the end. Then Grace comes with an emergency and goes to the first place. The name Jack is wrong, it is Jake, so change it by its position. Olivia goes home without waiting. Then the doctor calls the first patient: take this name out of the list, and print Next: and the name. Keep it short and simple for a beginner, no functions, no input and no comments.

2. A safer way, in the same chat:
In waiting_room.py, take Olivia out of the list by her name, not by her position. Change nothing else.

3. The guest list, in the same chat:
Create guests.py in the same style. Ask for guest names again and again until I type done, and collect them in an empty list. If a name is already in the list, print Already invited. At the end print how many guests there are, and then all of them with a number in front, like 1. Emma. Use enumerate. You can use input here.

4. The third color (Ask mode). First type colors.py yourself:
colors = ["red", "green", "blue"]
print(colors[3])

Then ask:
My program colors.py has two lines: colors = ["red", "green", "blue"] and then print(colors[3]). I want to see the third color, but I get IndexError: list index out of range. Why? Explain it in one or two short sentences for a beginner, and show me the corrected line. Do not create a file.

5. The backup (Ask mode). First type backup.py yourself:
team = ["Emma", "Jack"]
backup = team
team.append("Oscar")
print(backup)

Then ask:
My program backup.py has four lines: team = ["Emma", "Jack"], then backup = team, then team.append("Oscar"), then print(backup). The backup should have two names, but it shows three. Why? Explain it in one or two short sentences for a beginner, and show me the corrected line. Do not create a file.

Copilot trick, let Copilot ask the questions (Ask mode):
Give me a small quiz about Python lists. Show me three or four lines of code, and ask me what they print. Do not tell me the answer. Wait for my answer, and then tell me if it is right.

My answer to the quiz:
blue

Your turn:
Make a shopping list with four things. Add one, take one out, and print the last one with -1.

The finished programs are waiting_room.py, guests.py, colors.py and backup.py in this folder.
```

## Lecture 3: Slicing and Sorting

```text
1. The race (Agent mode):
Create race.py. Eight runners finished a race in this order: Emma, Jack, Olivia, Oscar, Grace, Leo, Ruby and Max. Store them in a list called runners. Use slices and print: the first three, the last two, the places 4 to 6, every second runner, and the list backwards. Each one in its own line with a short text in front, like First three: and then the names. Keep it short and simple for a beginner, no functions, no input and no comments.

2. The points, in the same chat:
Create scores.py in the same style. Store the points of a game in a list: 45, 82, 67, 90 and 58. Print them from low to high with sorted, then from high to low, and then the list again, to show that it did not change. Then sort the list itself with sort and print it. At the end print the highest, the lowest and the average.

3. The fruits, in the same chat:
Create fruits.py in the same style. The list is banana, Kiwi, apple, Fig, with big and small letters like here. Print it sorted three times: the normal way, then without looking at big and small letters, and then by the length of the word.

4. Nothing to see (Ask mode). First type lucky.py yourself:
numbers = [7, 3, 9]
result = numbers.sort()
print(result)

Then ask:
My program lucky.py has three lines: numbers = [7, 3, 9], then result = numbers.sort(), then print(result). I want to see the sorted numbers, but it shows None. Why? Explain it in one or two short sentences for a beginner, and show me the corrected line. Do not create a file.

5. The shoe sizes (Ask mode). First type shoes.py yourself:
sizes = ["9", "41", "100"]
print(sorted(sizes))

Then ask:
My program shoes.py has two lines: sizes = ["9", "41", "100"] and then print(sorted(sizes)). I want 9, 41, 100, but it shows ['100', '41', '9']. Why? Explain it in one or two short sentences for a beginner, and show me the corrected line. Do not create a file.

Copilot trick, ask for three ways (Ask mode, with scores.py open):
Show me three different ways to get the two highest numbers of the list in scores.py. One line of code for each way. Then tell me in one short sentence which one is best for a beginner. Do not change any file.

Your turn:
Write down six cities, print the last three, and then sort them by the length of the name.

The finished programs are race.py, scores.py, fruits.py, lucky.py and shoes.py in this folder.
```

## Lecture 4: Tuples

```text
1. Three cities (Agent mode):
Create places.py. Store three cities as tuples with the name, the latitude and the longitude: London 51.5 and -0.1, Cairo 30.0 and 31.2, Sydney -33.9 and 151.2. Put the three tuples in a list. Then loop over the list and unpack every tuple into three variables. If the latitude is above 0, print London is in the north, otherwise print Sydney is in the south, always with the right city name. Keep it short and simple for a beginner, no functions, no input and no comments.

2. The baking contest, in the same chat:
Create prize.py in the same style as places.py. Store the winners of a baking contest in one tuple: Emma, Jack, Olivia, Oscar and Grace. Unpack them into gold, silver, bronze and the rest with a star, and print each one in its own line with its name in front. The judge made a mistake: swap gold and silver in one line, and print both again.

3. Tell Copilot what you meant, in the same chat:
In prize.py you misunderstood the word star. I meant the star in the code. Print the rest in one line without a loop, like Rest: and then the names. Change nothing else.

4. A tuple with one day (Ask mode). First type days.py yourself:
days = ("Monday")
print(len(days))

Then ask:
My program days.py has two lines: days = ("Monday") and then print(len(days)). I want a tuple with one day, so I want to see 1, but it shows 6. Why? Explain it in one or two short sentences for a beginner, and show me the corrected line. Do not create a file.

5. The box (Ask mode). First type box.py yourself:
box = (30, 20, 15)
width, height = box
print(width, height)

Then ask:
My program box.py has three lines: box = (30, 20, 15), then width, height = box, then print(width, height). I get ValueError: too many values to unpack (expected 2, got 3). Why? Explain it in one or two short sentences for a beginner, and show me the corrected line, if I don't need the third number. Do not create a file.

Copilot trick, ask for a picture from everyday life (Ask mode):
Explain the difference between a list and a tuple with one example from a kitchen, no code. Two short sentences for a beginner. Do not create a file.

Your turn:
Make three tuples with a friend and a birthday, put them into a list, and print them with a loop.

The finished programs are places.py, prize.py, days.py and box.py in this folder.
```

## Lecture 5: Dictionaries

```text
1. The fruit shop (Agent mode):
Create prices.py for a small fruit shop. Store the prices in a dictionary: apple 0.50, banana 0.30, mango 1.80. Print the price of the mango. Then add kiwi for 0.40, change the banana to 0.35, and delete the apple. Loop over the dictionary and print every fruit with its price and two digits after the point, like mango: 1.80. At the end ask for a fruit. If it is in the dictionary print its price, otherwise print We do not have this. Keep it short and simple for a beginner, no functions and no comments.

2. The class votes, in the same chat:
Create votes.py in the same style. A class votes for the next trip: zoo, beach, zoo, museum, beach, zoo. Store the votes in a list. Count them with an empty dictionary, a for loop and get. Print every place with its number of votes, and at the end the winner, like Winner: zoo. No input this time.

3. The missing number (Ask mode). First type phones.py yourself:
phones = {"Emma": "555-0101", "Jack": "555-0102"}
print(phones["Olivia"])

Then ask:
My program phones.py has two lines: phones = {"Emma": "555-0101", "Jack": "555-0102"} and then print(phones["Olivia"]). I get KeyError: 'Olivia'. Why? Explain it in one or two short sentences for a beginner, and show me a line that prints not found instead of the error. Do not create a file.

4. Two people with one name (Ask mode). First type ages.py yourself:
ages = {"Emma": 30, "Jack": 25, "Emma": 41}
print(ages)

Then ask:
My program ages.py has two lines: ages = {"Emma": 30, "Jack": 25, "Emma": 41} and then print(ages). I have two people with the name Emma, but it shows only one. Why? Explain it in one or two short sentences for a beginner, and show me the corrected line. Do not create a file.

Copilot trick, give Copilot a role (with prices.py open):
You are a strict but friendly Python teacher. Look at prices.py. Give me a mark from 1 to 10, one thing that is good, and one thing I should do better. Three short lines, for a beginner. Do not change any file.

After the trick, in the same chat:
Good idea. Do this in prices.py, and change nothing else. Then show me the changed line.

Your turn:
Write your name into the program, and count how often every letter is there.

The finished programs are prices.py, votes.py, phones.py and ages.py in this folder.
```

## Lecture 6: Lists Inside Dictionaries

```text
1. The marks (Agent mode):
Create class_marks.py. Store the marks of three pupils in a dictionary, the name is the key and the value is a list: Emma 4, 5, 5, Jack 3, 4, 2, Olivia 5, 5, 4. Print all marks of Emma, and then the second mark of Jack. Jack gets a new mark, a 5, so add it to his list. Then loop over the dictionary and print every name with the average, like Emma: 4.7. Keep it short and simple for a beginner, no functions, no input and no comments.

2. The films, in the same chat:
Create movies.py in the same style. It is a list with three dictionaries. Each film has a title, a year and a rating: The Blue Door 2019 7.9, Night Train 2022 8.6, Lost Island 2024 8.2. Print the title of the first film. Then loop over the list and print every film in one line, like Night Train (2022): 8.6. At the end print only the titles with a rating above 8.

3. List or dictionary? (Ask mode). First type people.py yourself:
people = [{"name": "Emma", "age": 30}, {"name": "Jack", "age": 25}]
print(people["name"])

Then ask:
My program people.py has two lines: people = [{"name": "Emma", "age": 30}, {"name": "Jack", "age": 25}] and then print(people["name"]). I get TypeError: list indices must be integers or slices, not str. Why? Explain it in one or two short sentences for a beginner, and show me how to print the first name. Do not create a file.

4. The empty drawer (Ask mode). First type teams.py yourself:
teams = {}
teams["red"].append("Emma")
print(teams)

Then ask:
My program teams.py has three lines: teams = {}, then teams["red"].append("Emma"), then print(teams). I get KeyError: 'red'. Why? Explain it in one or two short sentences for a beginner, and show me the corrected line. Do not create a file.

Copilot trick, give Copilot messy text (Agent mode):
I copied this text from an email: Emma has 2 dogs and lives in Paris. Jack, 1 cat, Rome. Olivia lives in Oslo, she has no pets. Create neighbors.py with this data as a list of dictionaries, with the keys name, city and pets, where pets is a number. Then print the names of all people with pets. No functions and no comments.

Your turn:
Make a list with three books. Every book has a title, a writer and a number of pages. Print only the books with more than 200 pages.

The finished programs are class_marks.py, movies.py, people.py, teams.py and neighbors.py in this folder.
```

## Lecture 7: Sets

```text
1. Two friends (Agent mode):
Create sports.py. Emma likes tennis, swimming, football and chess. Jack likes football, chess and golf. Store them in two sets. Then print in four lines: what both like, everything together, what only Emma likes, and what only one of them likes. Print sorted lists, with a short text in front. Keep it short and simple for a beginner, no functions, no input and no comments.

2. The museum, in the same chat:
Create visitors.py in the same style. These people visited a museum, some came more than once: Emma, Jack, Emma, Olivia, Jack, Emma. Store them in a list. Print how many visits there were, and with a set how many different people came. Then ask for a name again and again until I type done, and print Yes, was here or No, never seen. You can use input here.

Copilot trick, give the chat a rule (Ask mode):
From now on in this chat: answer in one short sentence, and then the code. Nothing else. And do not create files, until I say it.

3. Take out the phone, in the same chat. First type bag.py yourself:
bag = {"book", "pen"}
bag.remove("phone")
print(bag)

Then ask:
bag = {"book", "pen"} and then bag.remove("phone") gives KeyError: 'phone'. I want no error, if it is not there. How?

4. Keep the order, in the same chat. First type songs.py yourself:
songs = ["Home", "Summer", "Home", "Rain"]
print(list(set(songs)))

Then ask:
songs = ["Home", "Summer", "Home", "Rain"] and then print(list(set(songs))) removes the double song, but the order is different. How do I keep the order?

Your turn:
Write down five foods that you like, and five foods that a friend likes. Find out what you can cook together.

A set has no order, so the order of the names can be different on your computer.

The finished programs are sports.py, visitors.py, bag.py and songs.py in this folder.
```

## Lecture 8: Comprehensions

```text
1. Half price (Agent mode):
Create half_price.py. A shop has four prices in a list: 20, 35, 50 and 8. Today everything costs half. First make a new list with a normal for loop and append, and print it. Then make the same list with a list comprehension, and print it. At the end make a list with only the old prices above 10, also with a list comprehension, and print it. Keep it short and simple for a beginner, no functions, no input and no comments.

2. The snacks, in the same chat:
Create snacks.py in the same style. The list has tea, banana, kiwi, strawberry and fig. Use only comprehensions, and print each result: all words in big letters, only the words with more than 4 letters, the text long or short for every word, a dictionary with every word and its number of letters, and a set with the first letters, printed as a sorted list.

3. Only the adults (Ask mode). First type adults.py yourself:
ages = [12, 35, 8, 41]
print([age if age > 17 for age in ages])

Then ask:
My program adults.py has two lines: ages = [12, 35, 8, 41] and then print([age if age > 17 for age in ages]). I want only the ages above 17, but I get SyntaxError: expected 'else' after 'if' expression. Why? Explain it in one or two short sentences for a beginner, and show me the corrected line. Do not create a file.

4. Numbers in a text (Ask mode). First type double.py yourself:
text = "4 8 15"
print([n * 2 for n in text.split()])

Then ask:
My program double.py has two lines: text = "4 8 15" and then print([n * 2 for n in text.split()]). I want 8, 16, 30, but it shows ['44', '88', '1515']. Why? Explain it in one or two short sentences for a beginner, and show me the corrected line. Do not create a file.

Copilot trick, unfold a long line (Ask mode):
I don't understand this line: big = [word.upper() for line in ["red bus", "old car"] for word in line.split() if word != "old"]. Write it again as normal for loops, so that a beginner can read it. Only the code. Do not create a file.

Your turn:
Take the numbers from 1 to 20, and make a list with only the even ones, in one line.

The finished programs are half_price.py, snacks.py, adults.py, double.py and big.py in this folder.
```

## Lecture 9: Choosing the Right One

```text
1. The wrong number (Agent mode). First type contacts.py yourself:
names = ["Olivia", "Emma", "Jack"]
numbers = ["555-0103", "555-0101", "555-0102"]

names.sort()
print(names[0], numbers[0])

Then ask:
My program contacts.py has two lists: names = ["Olivia", "Emma", "Jack"] and numbers = ["555-0103", "555-0101", "555-0102"]. After names.sort() Emma has the wrong number. Choose a better collection, and create contacts.py again with it. Print all contacts sorted by name, one per line, and then the number of Emma. Keep it short and simple for a beginner, no functions, no input and no comments. Tell me in one short sentence why your collection is better.

2. List or set? In the same chat:
Create speed.py in the same style. Make a list and a set with all the numbers from 0 to 999999. Look for the number 999999 one hundred times in the list, and then one hundred times in the set. Measure both times, and print them in seconds with five digits after the point, like List: and Set: in front.

3. Change the collection, in the same chat:
Create convert.py in the same style. Start with the list 3, 1, 3, 2. Make a tuple from it, then a sorted list without doubles, and print both. Then take the names Emma and Jack in one list, and the ages 30 and 25 in a second list, and make one dictionary from both with zip. Print the dictionary, then a list of its keys and a list of its values.

4. One guest (Ask mode). First type party_list.py yourself:
guests = list("Emma")
print(guests)

Then ask:
My program party_list.py has two lines: guests = list("Emma") and then print(guests). I want a list with one name, but it shows ['E', 'm', 'm', 'a']. Why? Explain it in one or two short sentences for a beginner, and show me the corrected line. Do not create a file.

Copilot trick, don't let Copilot agree with you (Ask mode):
I want to store the shopping list of my family in a set, because a set is fast. Don't agree with me. Tell me the best reason against it, and what I should use. Two short sentences, no code. Do not create a file.

Your turn:
Think of an app on your phone, and choose three things that it has to save. Which collection do you take for each one?

In speed.py, the times are different on every computer. The set is always faster.

The finished programs are contacts.py, speed.py, convert.py and party_list.py in this folder.
```

## Lecture 10: Case Study: Expense Tracker

```text
Step 1, add and list (Agent mode):
Create expenses.py, it helps me to see where my money goes. Keep all expenses in a list of dictionaries, each with a name, a category and an amount. Use while True and ask Command: again and again, with match and case. add asks for the name, the category and the amount, and saves them. list prints all expenses in neat columns, with two digits after the point, and then the total. done ends the program. For everything else print I do not know this command. Keep it short and simple for a beginner, no functions, no checks and no comments.

Step 2, the report, in the same chat:
Add the command report to expenses.py. It adds up the money for every category in a dictionary, and prints every category with its total in the same columns, the biggest first. No functions and no lambda. Change nothing else.

Step 3, undo, in the same chat:
Add the command undo to expenses.py. It takes the last expense out of the list, and prints Removed: and its name. Change nothing else.

Copilot trick, ask for a test list:
Make me a test list for expenses.py. Give me five things to type, one short line each, and what I should see. Take also the special cases, where something could go wrong. Do not change any file.

Repair the mistake, in the same chat:
Good test. If the list is empty, undo should print Nothing to undo. instead of the error. Fix this in expenses.py, and change nothing else.

Your turn:
Add a command with the name biggest. It should print the most expensive thing.

Test for step 1:
add, Coffee, Food, 3.5, add, Bus, Travel, 2.8, list, done

Test for step 2:
add, Coffee, Food, 3.5, add, Bus, Travel, 2.8, add, Pizza, Food, 12, report, done

The finished program is expenses.py in this folder.
```
