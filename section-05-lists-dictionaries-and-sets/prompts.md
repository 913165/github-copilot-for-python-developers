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
