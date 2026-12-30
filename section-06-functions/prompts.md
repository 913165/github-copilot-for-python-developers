# Functions: Copilot prompts

Copy a prompt, and paste it into the Copilot chat. Copilot can answer a little differently each time.

## Lecture 1: Introduction

```text
1. Three labels (Agent mode):
Create labels.py. It prints three labels for parcels, for Emma, Jack and Olivia. Each label has a line with 20 equals signs, then To: and the name, then Handle with care, and then the line again. Print an empty line between the labels. Use only print, no loop, no variables, no functions and no comments. Then run it.

Copilot trick, what do I write again and again? (Ask mode):
Look at labels.py. What do I write again and again? Tell me in two short sentences for a beginner, no code. Do not change any file.

2. Make a function (Agent mode):
In labels.py, put the repeated lines into one function called print_label, and call it three times. It prints exactly the same labels as before. Keep it short and simple for a beginner, no loop and no comments.

3. Functions that are ready (Agent mode):
Create ready_made.py. Store the temperatures 18, 25, 21, 30 and 19 in a list. Use only functions that Python already has, and print in one line each, with a short text in front: how many there are, the highest, the lowest, the average with one digit after the point, and the sorted list. Keep it short and simple for a beginner, no own functions, no imports and no comments.

Your turn:
Open one of your old programs, and ask Copilot: what do I write again and again?

After step 2, change Handle with care to Fragile. You only change it in one place.

The finished programs are labels.py and ready_made.py in this folder.
```

## Lecture 2: Your First Function

```text
1. The morning (Agent mode):
Create morning.py with two small functions. make_coffee prints Boil the water and Pour the coffee. feed_cat prints Open the can and Fill the bowl. A third function, start_day, prints Good morning, and calls the other two. Give every function a docstring with one short sentence. At the end call start_day, and then make_coffee one more time. Keep it short and simple for a beginner, no arguments and no comments.

2. The invitations, in the same chat:
Create invitation.py in the same style. A function print_line prints a line with 30 stars. A function print_invitation prints the line, then Garden Party, then Saturday at 5 pm, and then the line again. Ask how many invitations I need, and call print_invitation that many times with a for loop. You can use input here.

3. The call comes too early (Ask mode). First type early.py yourself:
say_hello()

def say_hello():
    print("Hello")

Then ask:
My program early.py calls say_hello() in the first line, and the function def say_hello(): print("Hello") stands below it. I get NameError: name 'say_hello' is not defined. Why? Explain it in one or two short sentences for a beginner, and show me the corrected program. Do not create a file.

4. The quiet bell (Ask mode). First type bell.py yourself:
def ring():
    print("Ding dong")

ring

Then ask:
My program bell.py has the function def ring(): print("Ding dong") and below it one line with only the word ring. There is no error, but nothing is printed. Why? Explain it in one or two short sentences for a beginner, and show me the corrected line. Do not create a file.

Copilot trick, let Copilot find a better name (Ask mode):
I have a function with the name do_it. It prints the opening hours of a library. Give me three better names, and tell me in one short sentence which one is the best. No code. Do not create a file.

Your turn:
Write a function that prints your address in three lines, and call it two times.

The finished programs are morning.py, invitation.py, early.py and bell.py in this folder.
```

## Lecture 3: Arguments and Default Values

```text
1. The coffee orders (Agent mode):
Create coffee_order.py. A function called order has the parameters drink, size and sugar. The size is medium and the sugar is 0, if I don't say anything. It prints one line, like latte, medium, sugar: 0. Call it four times: only latte, then tea and large, then mocha with sugar 2 by its name, and then all three by name in another order: sugar 1, drink espresso, size small. Keep it short and simple for a beginner, no input and no comments.

2. The cinema ticket, in the same chat:
Create ticket.py in the same style. A function ticket_price has the parameters age and weekend, and weekend is False, if I don't say anything. Children under 12 pay 5, everybody else pays 10, and at the weekend it costs 2 more. It prints one line, like Age 8: 5. Call it for age 8, for age 30, and for age 30 at the weekend.

3. The missing name (Ask mode). First type flowers.py yourself:
def send(flower, name):
    print(f"{flower} for {name}")

send("Roses")

Then ask:
My program flowers.py has the function def send(flower, name): print(f"{flower} for {name}") and then send("Roses"). I get TypeError: send() missing 1 required positional argument: 'name'. Why? Explain it in one or two short sentences for a beginner, and show me the corrected line. Do not create a file.

4. The guest list (Ask mode). First type party.py yourself:
def add_guest(name, guests=[]):
    guests.append(name)
    print(guests)

add_guest("Emma")
add_guest("Jack")

Then ask:
My program party.py has the function def add_guest(name, guests=[]): guests.append(name) and print(guests). I call add_guest("Emma") and then add_guest("Jack"). The second call shows ['Emma', 'Jack'], but I want a new list every time. Why? Explain it in one or two short sentences for a beginner, and show me the corrected function. Do not create a file.

Copilot trick, say what Copilot must not touch (Agent mode, with coffee_order.py open):
In coffee_order.py, change only the printed text, to a sentence like: One medium latte, please. Sugar: 0. Do not touch the line with def, and do not touch the four calls.

Your turn:
Write a function for a birthday card. It gets a name and an age, and a wish with a default value.

The finished programs are coffee_order.py, ticket.py, flowers.py and party.py in this folder.
```

## Lecture 4: Returning Results

```text
1. The pizza order (Agent mode):
Create pizza.py. A function total_price takes the number of pizzas and returns the price. One pizza costs 9, and for more than 5 pizzas it takes off 10 percent. A second function, per_person, takes the total and the number of people, and returns the part of each person. We order 6 pizzas for 4 people. Store both results in variables, and print them with two digits after the point, like Total: 20.00 and Each: 5.00. Keep it short and simple for a beginner, no input and no comments.

2. The weather, in the same chat:
Create weather.py in the same style. A function check_week takes a list of temperatures, and returns three things in one line: the lowest, the highest and the average. A second function, is_warm, takes one temperature, and returns True if it is above 20. Call check_week with 18, 25, 21, 30 and 19, unpack the result into three variables, and print each one with its name in front. At the end use is_warm with the average in an if, and print Warm week or Cold week.

3. The lost result (Ask mode). First type add.py yourself:
def add(a, b):
    print(a + b)

result = add(2, 3)
print(result * 2)

Then ask:
My program add.py has the function def add(a, b): print(a + b), then result = add(2, 3), and then print(result * 2). I see the 5, but then I get TypeError: unsupported operand type(s) for *: 'NoneType' and 'int'. Why? Explain it in one or two short sentences for a beginner, and show me the corrected line. Do not create a file.

4. The search (Ask mode). First type search.py yourself:
def has_name(names, wanted):
    for name in names:
        if name == wanted:
            return True
        else:
            return False

print(has_name(["Emma", "Jack"], "Jack"))

Then ask:
My program search.py has the function has_name(names, wanted). It has a for loop: for name in names, if name == wanted, return True, else, return False. has_name(["Emma", "Jack"], "Jack") gives False, but Jack is in the list. Why? Explain it in one or two short sentences for a beginner, and show me the corrected function. Keep the loop. Do not create a file.

Copilot trick, what did you decide without asking me? (Ask mode, in the chat of pizza.py):
When you wrote pizza.py, what did you decide without asking me? Give me three points, one short sentence each, for a beginner. No code. Do not change any file.

Your turn:
Write a function that gets a price and a discount in percent, and returns the new price.

The finished programs are pizza.py, weather.py, add.py and search.py in this folder.
```

## Lecture 5: *args and **kwargs

```text
1. The shopping bag (Agent mode):
Create shopping.py. A function add_prices takes any number of prices with a star, and returns the sum. Before that, it prints how many prices there are. Call it three times: with 2.5, 4 and 1.2, then with 10 and 5, and then without any price. Print the result every time with Total: in front. Keep it short and simple for a beginner, no loop, no input and no comments.

2. The cards, in the same chat:
Create people_cards.py in the same style. A function show_card takes a name, and any number of details with two stars. It prints the name, and then every detail in its own line, like city: Paris. You can use a loop here. Call it for Emma with city Paris and job Baker, and for Jack with city Rome, age 30 and pet Dog.

3. A list in the bag (Ask mode). First type sum_list.py yourself:
def add_all(*numbers):
    return sum(numbers)

prices = [3, 4, 5]
print(add_all(prices))

Then ask:
My program sum_list.py has the function def add_all(*numbers): return sum(numbers), then prices = [3, 4, 5], and then print(add_all(prices)). I get TypeError: unsupported operand type(s) for +: 'int' and 'list'. Why? Explain it in one or two short sentences for a beginner, and show me the corrected line. Do not create a file.

4. The trip to Oslo (Ask mode). First type trip_plan.py yourself:
def plan(city, *stops):
    print(city, stops)

plan(city="Oslo", "Park", "Museum")

Then ask:
My program trip_plan.py has the function def plan(city, *stops): print(city, stops), and then plan(city="Oslo", "Park", "Museum"). I get SyntaxError: positional argument follows keyword argument. Why? Explain it in one or two short sentences for a beginner, and show me the corrected line. Do not create a file.

Copilot trick, ask for a bad example (Ask mode):
Show me a bad example of *args: a function that is called wrong too easily. Then show me the same function in a good way, with normal parameters. Two or three lines of code each, and one short sentence why. For a beginner. Do not create a file.

Your turn:
Write a function that takes any number of words, and returns the longest one.

The finished programs are shopping.py, people_cards.py, sum_list.py and trip_plan.py in this folder.
```

## Lecture 6: Local and Global Variables

```text
1. Count the steps (Agent mode):
Create step_counter.py. The variable total_steps is 0, and it stands outside of all functions. A function walk takes a number of steps, and adds it to total_steps with global. A function show_total prints the total, like Total: 500. Then walk 2000 steps, show the total, walk 3500 steps, and show the total again. Keep it short and simple for a beginner, no input and no comments.

2. Without global, in the same chat:
Change step_counter.py, so that it works without global. walk takes the old total and the new steps, and returns the new total. show_total takes the total. The printed text stays the same. Keep it short and simple for a beginner.

3. The soup (Ask mode). First type lunch.py yourself:
def cook():
    meal = "Soup"

cook()
print(meal)

Then ask:
My program lunch.py has the function def cook(): meal = "Soup", then cook(), and then print(meal). I get NameError: name 'meal' is not defined. Why? Explain it in one or two short sentences for a beginner, and show me the corrected program. Do not create a file.

4. The visits (Ask mode). First type visits.py yourself:
visits = 10

def add_visit():
    visits = visits + 1
    print(visits)

add_visit()

Then ask:
My program visits.py has visits = 10, then the function def add_visit(): visits = visits + 1 and print(visits), and then add_visit(). I get UnboundLocalError: cannot access local variable 'visits' where it is not associated with a value. Why? Explain it in one or two short sentences for a beginner, and show me the corrected program without global. Do not create a file.

Copilot trick, tell Copilot your guess (Ask mode). First type riddle.py yourself:
x = 5

def change():
    x = 10
    print(x)

change()
print(x)

Then ask:
My program riddle.py: x = 5, then the function def change(): x = 10 and print(x), then change(), and then print(x). My guess: it prints 10 and 10. Am I right? If not, tell me in two short sentences where my thinking is wrong. No code. Do not create a file.

Your turn:
Write a function that gets the money in your wallet and a price, and returns the rest. Without global.

The finished programs are step_counter.py, lunch.py, visits.py and riddle.py in this folder.
```

## Lecture 7: Lambda Functions

```text
1. Sort the cities (Agent mode):
Create cities.py. It is a list of tuples with a city and its people in millions: Paris 2.1, Oslo 0.7, Rome 2.8, Copenhagen 0.6. Sort the list with sorted and a lambda, and print it three times: by the people, smallest first, then by the people, biggest first, and then by the length of the name. At the end find the biggest city with max and a lambda, and print only its name. Keep it short and simple for a beginner, no functions with def, no loop and no comments.

2. The calculator (Agent mode):
Create signs.py, a small calculator. A dictionary has the signs +, -, * and / as keys, and a lambda with two numbers as the value. Ask for the first number, the sign and the second number, and print the result. If the sign is not in the dictionary, print I do not know this sign. Keep it short and simple for a beginner, no functions with def and no comments.

3. No number (Ask mode). First type double_it.py yourself:
double = lambda n: n * 2
print(double)

Then ask:
My program double_it.py has two lines: double = lambda n: n * 2 and then print(double). I want to see a number, but it shows <function <lambda> at 0x7f85>. Why? Explain it in one or two short sentences for a beginner, and show me the corrected line for the number 5. Do not create a file.

4. Three buttons (Ask mode). First type buttons.py yourself:
buttons = [lambda: print(n) for n in range(3)]

for button in buttons:
    button()

Then ask:
My program buttons.py has buttons = [lambda: print(n) for n in range(3)], and then a for loop that calls every button. I want 0, 1, 2, but it shows 2, 2, 2. Why? Explain it in one or two short sentences for a beginner, and show me the corrected line. Do not create a file.

Copilot trick, ask when you should not use it (Ask mode):
When should I NOT use a lambda? Give me two short reasons for a beginner, and one line of code that should be a normal function. Do not create a file.

Your turn:
Make a list with five words, and sort them by their last letter.

The first version of double_it.py shows a different address on every computer.

The finished programs are cities.py, signs.py, double_it.py and buttons.py in this folder.
```

## Lecture 8: Type Hints

```text
1. The walk (Agent mode):
Create walk.py. A function walk_time takes a distance in kilometers and a speed, both with a point. The speed is 5.0, if I don't say anything. It returns the minutes as a whole number. A second function, describe, takes the minutes, and returns a text like 36 minutes. Use type hints everywhere. Use both functions for 3 kilometers, and print the text. Keep it short and simple for a beginner, no input, no imports and no comments.

2. The phone book, in the same chat:
Create phone_search.py in the same style. phones is a dictionary with Emma 555-0101 and Jack 555-0102. A function find_phone takes a name, and returns the number, or None if the name is not there. A function all_names returns a list with all names. Use type hints everywhere, also for the dictionary. Look for Olivia, and print the number, or Not found if it is None. At the end print all names.

3. The wrong type (Ask mode). First type twice.py yourself:
def twice(number: int) -> int:
    return number * 2

print(twice("7"))

Then ask:
My program twice.py has the function def twice(number: int) -> int: return number * 2, and then print(twice("7")). It shows 77, and there is no error. Why does Python not stop me? Explain it in one or two short sentences for a beginner, and show me the corrected line. Do not create a file.

4. The equals sign (Ask mode). First type hello.py yourself:
def greet(name=str):
    print("Hello", name)

greet()

Then ask:
My program hello.py has the function def greet(name=str): print("Hello", name), and then greet(). It shows Hello <class 'str'>. Why? Explain it in one or two short sentences for a beginner, and show me the corrected program. Do not create a file.

Copilot trick, one job for many files (Agent mode):
Add type hints to all functions in coffee_order.py and pizza.py. Change nothing else.

Your turn:
Take the function from your birthday card, and write the type hints on your own. Then ask Copilot, if they are right.

The files coffee_order_hints.py and pizza_hints.py are coffee_order.py and pizza.py with type hints.

The finished programs are walk.py, phone_search.py, twice.py, hello.py, coffee_order_hints.py and pizza_hints.py in this folder.
```

## Lecture 9: Decorators

```text
1. Start and done (Agent mode):
Create announce.py. A decorator called announce prints Start before a function, and Done after it. Use it with the @ sign for two functions: bake prints The cake is in the oven, and clean prints The kitchen is clean. Then call both. Keep it short and simple for a beginner, no arguments, no imports and no comments.

2. The stopwatch, in the same chat:
Create stopwatch.py in the same style. A decorator called stopwatch measures how long a function takes, and prints the name of the function and the seconds with two digits, like count_up: 0.50 seconds. It returns the result, and it works for every function, so use *args and **kwargs, and wraps from functools. The function count_up takes a number, and adds all numbers up to it with a for loop. Call it with 5 million, and print the result.

3. The missing wrapper (Ask mode). First type shout.py yourself:
def shout(func):
    def wrapper():
        print("Hey!")
        func()

@shout
def hello():
    print("Hello")

hello()

Then ask:
My program shout.py has a decorator: def shout(func), and inside it def wrapper() with print("Hey!") and func(). Nothing comes after the wrapper. I use @shout for the function hello, and call hello(). I get TypeError: 'NoneType' object is not callable. Why? Explain it in one or two short sentences for a beginner, and show me the corrected decorator. Do not create a file.

4. The lost price (Ask mode). First type work.py yourself:
def log(func):
    def wrapper():
        print("Working")
        func()
    return wrapper

@log
def price():
    return 20

print(price())

Then ask:
My program work.py has a decorator log. Its wrapper prints Working and calls func(), and log returns the wrapper. The function price has @log and returns 20. But print(price()) shows None. Why? Explain it in one or two short sentences for a beginner, and show me the corrected line. Do not create a file.

Copilot trick, ask for a drawing with arrows (Ask mode, with announce.py open):
Draw me with plain text and arrows what happens in announce.py, when I call bake. Not more than six short lines, for a beginner. Do not change any file.

Your turn:
Write a decorator that prints a line with stars before and after a function.

In stopwatch.py, the time is different on every computer.

The finished programs are announce.py, stopwatch.py, shout.py and work.py in this folder.
```

## Lecture 10: Case Study: Quiz Game

```text
Copilot trick, ask only for the skeleton (Ask mode):
I want to build a small quiz game in Python for the console, with questions and the answers a, b and c. Do not write the code yet. Give me only the names of three functions that I need, and for each one a short sentence: what goes in, and what comes out. Do not create a file.

Step 1, the quiz (Agent mode):
Good plan. Create quiz_game.py with these three functions: load_questions, ask_question and run_quiz. load_questions returns a list with three dictionaries, one line each, with question, choices as a list, and answer as a letter. The questions: What is the capital of Norway? Paris, Oslo, Rome. How many legs does a spider have? 6, 8, 10. Which planet is red? Venus, Saturn, Mars. ask_question takes one dictionary, prints the question and the choices with a, b and c in front, and returns the answer of the player. run_quiz asks all questions, prints Right! or Wrong, it is and the letter, and returns the score. At the end run the quiz, and print the score, like Score: 2 of 3. Keep it as short as possible for a beginner, no type hints, no docstrings, no main check, no imports and no comments.

Step 2, only a, b or c, in the same chat:
If the player types something else, not a, b or c, it counts as wrong. That is not fair. Change only ask_question: print Please type a, b or c, and ask again, until the answer is one of the three letters.

Step 3, the second chance, in the same chat:
Now a second chance. run_quiz takes the list of questions, and returns two things: the score and a list with the wrong questions. At the end print the score as before. If there are wrong questions, print Second chance, run the quiz again with only these questions, and print the new score. Keep it short, and do not touch load_questions and ask_question.

Your turn:
Add two questions of your own. And then add a function that says something nice, if the score is perfect.

Test for step 1:
b, a, c

Test for step 2:
x, b, b, c

Test for step 3:
b, a, a, b, c

The finished program is quiz_game.py in this folder.
```
