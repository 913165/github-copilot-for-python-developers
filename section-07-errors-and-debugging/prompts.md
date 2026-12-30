# Errors and Debugging: Copilot prompts

Copy a prompt, and paste it into the Copilot chat. Copilot can answer a little differently each time.

## Lecture 1: Introduction

```text
1. The restaurant bill (Agent mode):
Create split_bill.py. Ask for the bill and for the number of people, and print how much each person pays, with two digits after the point, like Each: 12.50. Keep it short and simple for a beginner, no functions, no error checks and no comments.

Copilot trick, ask Copilot to break your program (Ask mode):
How can a user break split_bill.py? Give me four inputs, and the name of the error for each one. One short line each, for a beginner. No code. Do not change any file.

2. The bracket (Ask mode). First type greeting.py yourself:
name = "Emma"
print("Hello", name

Then ask:
My program greeting.py has two lines: name = "Emma" and then print("Hello", name. I get SyntaxError: '(' was never closed. Why? Explain it in one or two short sentences for a beginner, and show me the corrected line. Do not create a file.

3. The wrong average (Ask mode). First type average_two.py yourself:
first = 10
second = 20

average = first + second / 2
print("Average:", average)

Then ask:
My program average_two.py has first = 10 and second = 20, and then average = first + second / 2. It prints 20.0, but I expect 15. There is no error message. Why? Explain it in one or two short sentences for a beginner, and show me the corrected line. Do not create a file.

Your turn:
Take one of your old programs, and ask Copilot: how can a user break it?

Test for split_bill.py:
100 and 4
100 and 0
100 and four

The finished programs are split_bill.py, greeting.py and average_two.py in this folder.
```

## Lecture 2: try and except

```text
1. The birthday candles (Agent mode):
Create candles.py. Ask for the age, and print how many candles we need, like We need 8 candles. If the input is not a number, catch only this error, and print Please type a number, like 8. Keep it short and simple for a beginner, no functions, no loop and no comments.

2. Ask again, in the same chat:
Now candles.py asks again, until the age is a number. Use while True and break, and put as little as possible into the try. Keep it short and simple for a beginner.

3. The cookies, in the same chat:
Create cookies.py in the same style. Ask for the number of cookies and the number of kids. Print how many cookies each kid gets, as a whole number, and how many are left. If the input is not a number, print Please type a number. If there are zero kids, catch the ZeroDivisionError, and print No kids, no cookies. No if and no loop.

4. The tickets (Ask mode). First type tickets.py yourself:
try:
    tickets = int(input("How many tickets? "))
    print("Price:", tikets * 9)
except:
    print("Please type a number")

Then ask:
My program tickets.py has a try with tickets = int(input("How many tickets? ")) and print("Price:", tikets * 9), and then except: with print("Please type a number"). I type 3, but it says Please type a number. Why? Explain it in one or two short sentences for a beginner, and show me the corrected program. Do not create a file.

5. The pages (Ask mode). First type pages.py yourself:
try:
    pages = int(input("Pages: "))
except ValueError:
    print("That is not a number")

print("Half:", pages / 2)

Then ask:
My program pages.py has a try with pages = int(input("Pages: ")), and except ValueError: with print("That is not a number"). Below that is print("Half:", pages / 2). I type abc, and I get NameError: name 'pages' is not defined. Why? Explain it in one or two short sentences for a beginner, and show me the corrected program. Do not create a file.

Copilot trick, ask which errors can really happen (Ask mode, with cookies.py open):
Look at cookies.py. Which errors can really happen in the try block? Give me the name of each error, and when it happens, one short line each. For a beginner, no code. Do not change any file.

Your turn:
Take split_bill.py, the program for the restaurant bill, and catch both errors.

The finished programs are candles.py, cookies.py, tickets.py and pages.py in this folder.
```

## Lecture 3: else and finally

```text
1. The coffee machine (Agent mode):
Create coffee_machine.py. A function make_coffee takes the cups as text. It prints Machine on. Then it tries to change the text into a number. If that fails, it prints That is not a number. If it works, it prints Making 2 cups, in else. And it always prints Machine off, in finally. Call it with "2" and with "two", with an empty line between them. Keep it short and simple for a beginner, no comments.

2. The photo booth, in the same chat:
Create photo_booth.py in the same style. A function take_photo takes the money as text. It prints Light on, and changes the money into a number. If it is less than 5, it prints Not enough money, and returns False. If it is enough, it prints Smile, and returns True. If the text is not a number, it prints Please put in a coin, and returns False. In finally, it always prints Light off. Call it with "5", "2" and "button", and print the result every time.

3. The hot oven (Ask mode). First type oven.py yourself:
def bake(minutes):
    print("Oven on")
    number = int(minutes)
    print("Bread is ready after", number, "minutes")
    print("Oven off")

bake("forty")

Then ask:
My program oven.py has a function bake(minutes): print("Oven on"), number = int(minutes), print("Bread is ready after", number, "minutes"), print("Oven off"). I call bake("forty"), I get a ValueError, and Oven off never comes. The oven must always go off, but I still want to see the error. Explain it in one or two short sentences for a beginner, and show me the corrected function. Do not create a file.

4. The half (Ask mode). First type half.py yourself:
def half(text):
    try:
        return int(text) / 2
    except ValueError:
        return 0
    finally:
        return "Done"

print(half("8"))

Then ask:
My program half.py has a function half(text): try: return int(text) / 2, except ValueError: return 0, finally: return "Done". print(half("8")) shows Done, and not 4.0. Python also shows SyntaxWarning: 'return' in a 'finally' block. Why? Explain it in one or two short sentences for a beginner, and show me the corrected function. Do not create a file.

Copilot trick, ask for a table (Ask mode):
Make a small table: when do try, except, else and finally run? The rows are: no error, an error that I catch, an error that I do not catch. Write only yes or no into the table, no code and no other text. Do not create a file.

Your turn:
Write a function for a car. The engine starts, you drive some kilometers, and the engine always stops.

oven.py still ends with an error. That is right: first the oven goes off, and then you see the error.

The finished programs are coffee_machine.py, photo_booth.py, oven.py and half.py in this folder.
```

## Lecture 4: Making Your Own Exceptions

```text
1. The roller coaster (Agent mode):
Create roller_coaster.py. A function check_height takes a height in centimeters. If it is less than 120, it raises a ValueError with the message You must be at least 120 cm tall. If not, it prints Enjoy the ride. Call it with 140 and with 110 inside one try, and print the message of the error. Keep it short and simple for a beginner, no comments.

2. The swimming pool, in the same chat:
Create swimming_pool.py in the same style. Make two own exceptions, TooYoungError and PoolFullError, with only pass inside. A function enter_pool takes a name, an age and the number of people in the pool. Under 12, it raises TooYoungError with Please bring your parents. With 50 people or more, it raises PoolFullError with Please wait ten minutes. If everything is fine, it prints Emma: Have fun. Go through a list with three visitors: Emma, 30, 20, then Jack, 9, 20, then Olivia, 25, 50. Catch each error in its own except, and print the name, and Too young: or Pool is full: with the message.

3. The door (Ask mode). First type door.py yourself:
def open_door(code):
    if code != "1234":
        raise "Wrong code"
    print("The door is open")

open_door("9999")

Then ask:
My program door.py has a function open_door(code): if code != "1234": raise "Wrong code". I call open_door("9999"), and I get TypeError: exceptions must derive from BaseException. Why? Explain it in one or two short sentences for a beginner, and show me the corrected line. Do not create a file.

4. The parcel (Ask mode). First type parcel.py yourself:
class TooHeavyError(Exception):
    pass

try:
    raise TooHeavyError("Only 20 kilos, please")
except Exception:
    print("Something went wrong")
except TooHeavyError as error:
    print(error)

Then ask:
My program parcel.py has its own exception TooHeavyError. In a try it raises TooHeavyError("Only 20 kilos, please"). First comes except Exception: print("Something went wrong"), and then except TooHeavyError as error: print(error). It always prints Something went wrong. Why? Explain it in one or two short sentences for a beginner, and show me the corrected order. Do not create a file.

Copilot trick, let Copilot write the message (Ask mode):
My program shows this message to a visitor at a roller coaster: ValueError: height must be >= 120. Write three better messages. Each one says what is wrong, and what the visitor can do now. Short and friendly, one line each. Do not create a file.

Your turn:
Write a function for a lift. If there are more than 8 people, it raises your own exception.

door.py still ends with an error. That is right: it is your own error, with your own message.

The finished programs are roller_coaster.py, swimming_pool.py, door.py and parcel.py in this folder.
```

## Lecture 5: Reading a Traceback

```text
1. The party (Agent mode):
Create party_costs.py. A function price_of takes an item, and returns its price from a dictionary with cake 25 and juice 8. A function total_cost takes a list of items, and returns the sum, with a loop and price_of. A function show_costs takes a name and a list, and prints a line like Emma pays 33. Call it for Emma with cake and juice, and for Jack with cake and balloons. No error checks, please, I want to see the error. Keep it short and simple for a beginner, no comments.

Copilot trick, ask for three causes, not for one repair (Ask mode):
party_costs.py stops with KeyError: 'balloons' in the line return prices[item]. Do not fix it yet. Give me three possible causes, the most likely one first, one short sentence each, for a beginner. No code. Do not change any file.

2. The five common errors (Agent mode):
Create error_names.py. A function show_error takes a small function, calls it inside a try, catches every Exception, and prints the name of the error and its message. Call it with five lambdas: 7 + "7", then [1, 2][5], then {"tea": 3}["milk"], then "hello".push("!"), and then int("ten"). Keep it short and simple for a beginner, no comments.

Without Copilot. Type names.py yourself, run it, and read the whole message:
guests = ["Emma", "Jack"]
print(gests)

3. The empty list (Ask mode). First type grades.py yourself:
import statistics

grades = {"Emma": [2, 1, 3], "Jack": []}

for name, numbers in grades.items():
    print(name, statistics.mean(numbers))

Then ask:
My program grades.py has grades = {"Emma": [2, 1, 3], "Jack": []}, and a for loop over name, numbers in grades.items() that prints name and statistics.mean(numbers). I get StatisticsError: mean requires at least one data point, and the last file in the traceback is statistics.py, not my file. Is Python broken? Explain it in one or two short sentences for a beginner, and show me the corrected loop. If the list is empty, print that Jack has no grades yet. Do not create a file.

Your turn:
Take an old program, and make a mistake on purpose. Then read the traceback, from the bottom to the top.

The finished programs are party_costs.py, error_names.py, names.py and grades.py in this folder.
```

## Lecture 6: Using the Debugger

```text
Copilot trick, ask where to stop, not what is wrong (Ask mode). First type movie_night.py yourself:
prices = [12, 8, 15]
voucher = 5

total = 0
for price in prices:
    total = total + price
    total = total - voucher

print("Total:", total)

Then ask:
My program movie_night.py: prices = [12, 8, 15], voucher = 5, total = 0, then for price in prices: total = total + price and total = total - voucher, and at the end print("Total:", total). It shows 20, but I expect 30. Do not tell me the mistake. In which line should I set a breakpoint, and which variables should I watch? Two short sentences for a beginner. No code. Do not create a file.

1. One hundred days (Agent mode):
Create daily_steps.py. A function minutes_for takes a day, calculates rest = day * 37 % 50, and returns 600 / rest. A loop goes through the days 1 to 100, and adds minutes_for(day) to total. At the end print the total as a whole number. No error checks, please, I want to debug it. Keep it short and simple for a beginner, no comments.

2. The repair, in the same chat:
In daily_steps.py, rest is 0 on day 50, and the program stops. If rest is 0, minutes_for returns 0. Change only this function.

Your turn:
Take the quiz from the last section, set a red dot in the loop, and watch how the score changes.

The condition for the breakpoint in daily_steps.py, line 3, before the repair:
rest == 0

The finished programs are movie_night.py and daily_steps.py in this folder.
```

## Lecture 7: Case Study: Cash Machine

```text
Step 1, not enough money (Agent mode):
Create cash_machine.py. Make an own exception NotEnoughMoneyError, with only pass inside. A function withdraw takes the balance and the amount. If the amount is more than the balance, it raises NotEnoughMoneyError with a message like You only have 5000 rupees. If not, it returns the new balance. The balance is 5000 at the start. Ask for the amount, use withdraw, and print a line like New balance: 3000 rupees. Catch NotEnoughMoneyError, and print its message. Keep it short and simple for a beginner, no type hints, no main check and no comments.

Step 2, more rules, in the same chat:
Now two more things. Make a second exception WrongAmountError. withdraw raises it with The amount must be more than 0, or with I only have notes of 500 rupees, if the amount is not a multiple of 500. And if the input is not a number, print Please type a number. Every error has its own except. Keep it short.

Copilot trick, ask for a test table (Ask mode):
Make a test table for cash_machine.py with the balance 5000. Six rows, two columns: what I type, and what the machine should print. Include good inputs, bad inputs and the limits. Only the table, no other text. Do not change any file.

Step 3, again and again, in the same chat (Agent mode):
Now the machine asks again and again, until I type q. After an error it asks again, too, and the balance stays the same. And at the end, it always prints Please take your card, in finally. Keep it short, and do not touch withdraw and the exceptions.

Your turn:
Add a limit, not more than 2000 at once. And after three mistakes, the machine keeps your card.

Test for step 2, one after the other:
500, 5000, 0, 501, 5500, hello

Test for step 3:
2000, 700, 4000, 500, q

The finished program is cash_machine.py in this folder.
```
