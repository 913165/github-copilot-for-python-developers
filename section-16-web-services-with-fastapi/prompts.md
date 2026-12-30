# Web Services with FastAPI: Copilot prompts

Copy a prompt, and paste it into the Copilot chat. Copilot can answer a little differently each time.

## Lecture 1: Introduction

```text
1. bakery.py (Agent mode):
Create bakery.py with FastAPI. The address / says that the bakery is open, and the address /bread gives the name, the price and how many are left: Rye bread, 4.50, 7. Short and simple for a beginner, no type hints, no docstrings and no comments.

2. The next step (Ask mode):
I open http://127.0.0.1:8000/cake in my browser, and I see detail: Not Found. Did my program crash? One or two short sentences for a beginner. Do not create a file, and do not run anything.

3. ask_bakery.py (Agent mode):
Create ask_bakery.py. It asks http://127.0.0.1:8000/bread with requests, waits at most 5 seconds, and prints one sentence with the name, the price and how many are left. Short and simple for a beginner, no type hints, no docstrings and no comments.

4. ask_bakery.py (Ask mode):
My ask_bakery.py worked yesterday, and today it stops with requests.exceptions.ConnectionError, connection refused, for 127.0.0.1 and port 8000. I changed nothing. Why? One or two short sentences for a beginner. Do not create a file, and do not run anything.

Copilot trick, let Copilot play the web service (Agent mode):
Play the web service of a small cinema with three invented movies, each with id, title, time and free seats. I write an address, and you answer only with the JSON, no other text. The first address is /movies/today

5. The next step (Agent mode):
/movies/9

Your turn:
A third window, /cake: name, price, and how many are left.

Install it first, in your virtual environment: pip install "fastapi[standard]" requests
Start the service: fastapi dev bakery.py
Then start ask_bakery.py in a second terminal.

The finished programs are bakery.py and ask_bakery.py in this folder.
```

## Lecture 2: How Web Services Work

```text
1. hotel.py (Agent mode):
Create hotel.py with FastAPI. The address /rooms returns free: 3 and price: 80. The address /breakfast has 12 eggs and 0 guests, and returns eggs_per_guest, eggs divided by guests. Leave it exactly like this, I want to see the error. Short and simple for a beginner, no type hints, no docstrings and no comments.

2. look_inside.py (Agent mode):
Create look_inside.py. It asks http://127.0.0.1:8000/rooms with requests, waits at most 5 seconds, and prints three lines about the request: method, url, User-Agent. Then an empty line, and three lines about the response: status code with reason, Content-Type, text. Use the names request and response. Short and simple for a beginner, no type hints, no docstrings and no comments.

3. check_hotel.py (Agent mode):
Create check_hotel.py. It asks the addresses /rooms, /pool and /breakfast at http://127.0.0.1:8000 with requests, waits at most 5 seconds, and prints for each one the address, the status code and one of these words: fine, my mistake (400 to 499), their mistake (500 and more). Short and simple for a beginner, no type hints, no docstrings and no comments.

4. breakfast.py (Ask mode). First type breakfast.py yourself:
import requests

response = requests.get("http://127.0.0.1:8000/breakfast", timeout=5)
print(response.json()["eggs_per_guest"])

Then ask:
My breakfast.py stops with requests.exceptions.JSONDecodeError: Expecting value: line 1 column 1. The address is /breakfast in hotel.py. Why? Two short sentences for a beginner. Do not create a file, and do not run anything.

5. breakfast.py (Agent mode):
Add one line to breakfast.py, so that it stops with a clear message, when the answer is not okay. Change nothing else.

Copilot trick, let the browser write your request (Ask mode):
I copied this in Chrome with Copy as cURL: curl 'http://127.0.0.1:8000/rooms' -H 'Accept: application/json' -H 'Accept-Language: en-US,en;q=0.9' -H 'User-Agent: Mozilla/5.0' Write the same request in Python with requests, as short as possible. Show only the code. Do not create a file, and do not run anything.

Your turn:
No guests? Give back 0 eggs, and run the check again.

The finished programs are hotel.py, look_inside.py, check_hotel.py and breakfast.py in this folder.
```

## Lecture 3: Your First API

```text
1. ice_cream.py (Agent mode). First type ice_cream.py yourself:
from fastapi import FastAPI

app = FastAPI()


@app.get("/flavors")
def flavors():
    return ["Vanilla", "Lemon", "Mango"]

Then ask:
Add two addresses to ice_cream.py: /today gives one random flavor and a price of 3.50, and /van gives the street, Market Street, and until: 18. Put the flavors in one list at the top, and give the app the title Ice Cream Van. Short and simple for a beginner, no type hints, no docstrings and no comments.

2. The next step (Ask mode):
The browser shows only null at /toppings, and there is no error. Why? Two short sentences for a beginner. Do not create a file, and do not run anything.

3. The next step (Ask mode):
The browser shows Not Found at /drinks. But the function is there. Why? Two short sentences for a beginner. Do not create a file, and do not run anything.

Copilot trick, let Copilot be your customer (Ask mode):
You are a hungry customer of my ice cream van. You can only ask these addresses: /flavors, /today, /van, /toppings and /drinks. Which three things do you want to know, and cannot ask? Give me one short line for each, with a good address. Do not create a file, and do not run anything.

Your turn:
Add /open: true, if the van is there. Then try it in /docs.

The finished program is ice_cream.py in this folder.
```

## Lecture 4: Path and Query Values

```text
1. shoes.py (Agent mode):
Create shoes.py with FastAPI. A dictionary SHOES has the numbers 1 to 4: Runner, red, 55. Walker, blue, 80. Boot, red, 120. Sandal, green, 30. Each shoe has name, color and price. The address /shoes/{number} gives one shoe. Short and simple for a beginner, no type hints, no docstrings and no comments.

2. shoes.py (Ask mode):
I open /shoes/2 in the browser, and I see Internal Server Error. The terminal says KeyError: '2'. But number 2 is in the dictionary. Why, and what is the smallest change in shoes.py? Two short sentences for a beginner, and the changed line. Do not create a file, and do not run anything.

3. shoes.py (Agent mode):
Add the address /shoes to shoes.py. It gives a list of all shoes, with two optional query values: color, and max_price. Without them it gives every shoe. Short and simple for a beginner, with a normal for loop, no docstrings and no comments.

4. The next step (Ask mode):
/shoes/sale answers: Input should be a valid integer, unable to parse string as an integer. Why, and what do I change? Two short sentences for a beginner. Do not create a file, and do not run anything.

Copilot trick, let Copilot attack your program (Ask mode):
Try to break shoes.py. Give me five tricky addresses, and for each one only the status code that you expect. One short line each, no other text. Do not create a file, and do not run anything.

5. try_shoes.py (Agent mode):
Create try_shoes.py. It asks these five addresses at http://127.0.0.1:8000 with requests, waits at most 5 seconds, and prints for each one the address, the real status code, and right or wrong for your guess. Short and simple for a beginner, no type hints, no docstrings and no comments.

Your turn:
Add min_price, and find the 2 shoes between 50 and 100 dollars.

The finished programs are shoes.py and try_shoes.py in this folder.
```

## Lecture 5: Sending Data with POST

```text
1. lost_office.py (Agent mode):
Create lost_office.py with FastAPI, for a lost and found office. A list THINGS is empty at the start. A pydantic model Thing has name, place, and color with the default unknown. GET /things gives the list. POST /things takes a Thing, saves it in the list, and returns its number, starting with 1, and the thing. Short and simple for a beginner, no docstrings and no comments.

2. lost_office.py (Ask mode):
The umbrella was in my lost and found office. I changed one line in lost_office.py and saved it. Now GET /things gives an empty list. Where is the umbrella? Two short sentences for a beginner. Do not create a file, and do not run anything.

3. bring_thing.py (Agent mode):
Create bring_thing.py. It brings a blue umbrella from Bus 12 to POST http://127.0.0.1:8000/things with requests, waits at most 5 seconds, and prints the status code and one sentence with the number. Short and simple for a beginner, no type hints, no docstrings and no comments.

4. bring_thing.py (Ask mode):
In bring_thing.py I wrote data= and not json=. Now it stops with 422 Client Error: Unprocessable Content. But I send the same dictionary. Why? Two short sentences for a beginner. Do not create a file, and do not run anything.

Copilot trick, let Copilot translate (Ask mode):
Turn this message into JSON for POST /things, so that it fits the model Thing. Message: Hi, this is Emma. I was at the main station this morning, and next to the ticket machine there was a small brown bag, so I took it with me. Show only the JSON. Do not create a file, and do not run anything.

Your turn:
Add the field finder. Then bring a key without a color.

The finished programs are lost_office.py and bring_thing.py in this folder.
```

## Lecture 6: Checking the Input

```text
1. table_booking.py (Agent mode):
Create table_booking.py with FastAPI, for a restaurant. A list BOOKINGS is empty at the start. A pydantic model Booking has name, guests as int, and time as str. POST /bookings saves the booking in the list and returns its number, starting with 1, and the booking, with status 201. No checks yet. Short and simple for a beginner, no docstrings and no comments.

2. table_booking.py (Agent mode):
Add checks to Booking in table_booking.py with Field: name has 2 to 40 characters, guests is 1 to 8, and time looks like 19:30, with a simple pattern for two digits, a colon and two digits. Change nothing else.

3. table_booking.py (Agent mode):
The time 25:99 still goes through. Our kitchen takes bookings from 17:00 to 21:30. Add a field_validator for time in table_booking.py, with a clear message. Keep it short: the text times can be compared directly. Change nothing else.

4. table_booking.py (Ask mode):
I sent guests as the text "4" with quotes, and table_booking.py accepts it and saves the number 4. But the text "four" gives an error. Why? Two short sentences for a beginner. Do not create a file, and do not run anything.

Copilot trick, let Copilot sit on the border (Agent mode):
Create try_bookings.py. It tests the borders of table_booking.py: for guests 1, 8, 0 and 9, and for time 17:00, 21:30, 16:59 and 21:31. A normal booking is name Emma, guests 4, time 19:30, and each test changes only one value. Send each one with POST to http://127.0.0.1:8000/bookings with requests, wait at most 5 seconds, and print the changed value, and then ok, or the message of the first error. One loop, no type hints, no docstrings and no comments.

Your turn:
Two spaces are a name, too. Ask Copilot to remove them first.

The finished programs are table_booking.py and try_bookings.py in this folder.
```

## Lecture 7: Changing and Deleting

```text
1. booking_desk.py (Agent mode):
Create booking_desk.py with FastAPI. A dictionary BOOKINGS starts with 1: Emma, 4 guests, 19:30, and 2: Oliver, 2 guests, 18:00. A pydantic model Booking has name, guests and time. GET /bookings gives the dictionary. PUT /bookings/{number} replaces a booking and returns it. DELETE /bookings/{number} removes it, with status 204. No checks for a missing number yet. Short and simple for a beginner, no docstrings and no comments.

2. booking_desk.py (Agent mode):
Add PATCH /bookings/{number} to booking_desk.py. A second model BookingChange has the same three fields, but all are optional with None. It changes only the fields that were sent, and returns the booking. Use exclude_unset. Change nothing else.

3. phone_calls.py (Agent mode):
Create phone_calls.py. Emma, number 1, calls and wants 20:00: send a PATCH. Oliver, number 2, cancels: send a DELETE. Then get all bookings from http://127.0.0.1:8000/bookings and print them. Use requests, wait at most 5 seconds, and print the status code of each call. Short and simple for a beginner, no type hints, no docstrings and no comments.

4. booking_desk.py (Ask mode):
I forgot exclude_unset=True in the PATCH of booking_desk.py. I send only the time, and after that, name and guests are null. Why? Two short sentences for a beginner. Do not create a file, and do not run anything.

Copilot trick, let Copilot tell the story of your log (Ask mode):
This is the log of booking_desk.py: PATCH /bookings/1 200, DELETE /bookings/2 204, GET /bookings 200, PATCH /bookings/1 200, DELETE /bookings/2 500. Tell me what happened at the desk, like a short story, one short sentence for each line. What should I look at? Do not create a file, and do not run anything.

Your turn:
Bring Oliver back with PUT and the number 2.

The finished programs are booking_desk.py and phone_calls.py in this folder.
```

## Lecture 8: Clear Error Answers

```text
1. lockers.py (Agent mode):
Create lockers.py with FastAPI, for parcel lockers. A dictionary LOCKERS has 1: code 4711, parcel books, and 2: code 8080, parcel None. The codes are text. POST /lockers/{number}/open has a query value code. It returns the parcel, and after that the locker is empty. No checks yet. Short and simple for a beginner, no type hints where they are not needed, no docstrings and no comments.

2. lockers.py (Agent mode):
Add clear errors to lockers.py with HTTPException: 404 if there is no such locker, 403 if the code is wrong, and 409 if the locker is already empty. Each one with a short and friendly message. Change nothing else.

3. lockers.py (Ask mode):
In lockers.py I wrote return {"error": "Incorrect code"} and not raise HTTPException. Now the other program thinks that everything is fine. Why? Two short sentences for a beginner. Do not create a file, and do not run anything.

4. open_locker.py (Agent mode):
Create open_locker.py. It asks for the locker number and the code with input, sends POST to http://127.0.0.1:8000/lockers/{number}/open with requests, waits at most 5 seconds, and prints your parcel, or the detail of the error. Short and simple for a beginner, no type hints where they are not needed, no docstrings and no comments.

Copilot trick, let Copilot write for your grandmother (Ask mode):
Rewrite only the three detail texts in lockers.py, so that my grandmother knows what she can do next. Friendly, and at most ten words each. Show only the three texts, with their status code. Do not create a file, and do not run anything.

Your turn:
Repair /shoes/0, and run try_shoes.py again.

The finished programs are lockers.py and open_locker.py in this folder.
```

## Lecture 9: Dependencies

```text
1. pet_shop.py (Agent mode):
Create pet_shop.py with FastAPI. Three addresses give lists: /dogs, /cats and /fish. Each one needs the same three lines at the start: a query value limit with the default 10, it must be between 1 and 100, or HTTPException 400. Write these lines in every function, I want to see the repetition. Three invented English names in each list. Short and simple for a beginner, no type hints where they are not needed, no docstrings and no comments.

2. pet_shop.py (Agent mode):
In pet_shop.py, move the check of limit into one function check_limit, and use it in all three addresses with Depends. Use Annotated. Change nothing else.

3. pet_shop.py (Agent mode):
Add a second dependency to pet_shop.py: check_key reads the header X-Shop-Key, and gives 401 if it is not the text demo-key. Use it for the whole app, with dependencies in FastAPI(). Change nothing else.

4. pet_shop.py (Ask mode). First type visit_shop.py yourself:
import requests

key = {"X-Shop-Key": "demo-key"}
response = requests.get("http://127.0.0.1:8000/dogs", headers=key, timeout=5)
print(response.status_code, response.json())

Then ask:
In pet_shop.py I wrote Depends(check_limit()) with brackets. Now the program does not even start. Why? Two short sentences for a beginner. Do not create a file, and do not run anything.

Copilot trick, explain it with a story (Ask mode):
Explain Depends to me with a story from a restaurant kitchen. At most four short sentences. Then one sentence: where the story does not fit. Do not create a file, and do not run anything.

Your turn:
A third check prints the time of every visit.

The finished programs are pet_shop.py and visit_shop.py in this folder.
```

## Lecture 10: Splitting into Routers

```text
1. zoo.py (Agent mode):
Create zoo.py with FastAPI, everything in one file: /animals gives a list with Lion and Penguin, /animals/{name} gives one animal with its food, /tickets/prices gives adult 18 and child 9, and POST /tickets takes a pydantic model Ticket with kind and count, and returns the total price. Clear 404 if something does not exist. Short and simple for a beginner, no type hints where they are not needed, no docstrings and no comments.

2. zoo.py (Agent mode):
Split zoo.py into a package zoo with APIRouter: zoo/main.py, zoo/animals.py, zoo/tickets.py and an empty zoo/__init__.py. Use a prefix and tags in each router. The addresses must stay the same. Use relative imports. Short and simple for a beginner, no type hints where they are not needed, no docstrings and no comments.

3. zoo/main.py (Ask mode):
In zoo/main.py I forgot app.include_router(tickets_router). There is no error at the start, but /tickets/prices gives Not Found. Why? Two short sentences for a beginner. Do not create a file, and do not run anything.

4. zoo/main.py (Ask mode):
I start the zoo with python zoo/main.py, and I get: ImportError: attempted relative import with no known parent package. Why, and how do I start it? Two short sentences for a beginner. Do not create a file, and do not run anything.

Copilot trick, let Copilot draw a map (Ask mode):
Draw the package zoo as a small Mermaid flowchart from left to right: main.py in the middle, the routers, and their addresses. At most 8 boxes. Show only the Mermaid code. Do not create a file, and do not run anything.

Your turn:
Add zoo/restaurant.py with /menu, and connect it.

Start the package from the folder above it: fastapi dev zoo/main.py

The finished programs are zoo.py, zoo/__init__.py, zoo/main.py, zoo/animals.py and zoo/tickets.py in this folder.
```

## Lecture 11: Case Study: Recipe Service

```text
1. Step 1, the models (Agent mode):
We build a recipe service, step by step. Step 1: create recipes/models.py with two pydantic models. Recipe has title with 2 to 60 characters, minutes from 1 to 300, and ingredients, a list with at least one text. RecipeChange has the same three fields with the same checks, but all are optional. Short and simple for a beginner, no type hints where they are not needed, no docstrings and no comments.

2. Step 2, the store (Agent mode):
Step 2: create recipes/store.py. It keeps the recipes in the file recipes.json, a dictionary with the number as key. Two functions: load_recipes gives the dictionary with int keys, and an empty one if there is no file. save_recipes writes it. Use pathlib and json. Short and simple for a beginner, no type hints where they are not needed, no docstrings and no comments.

3. Step 3, the router (Agent mode):
Step 3: create recipes/router.py with an APIRouter, prefix /recipes. GET gives all recipes, with an optional query value max_minutes. POST saves a new one with the next free number, status 201. GET, PATCH and DELETE for /recipes/{number}, DELETE with 204. The 404 for a missing recipe is only in one dependency, find_recipe. Use models.py and store.py with relative imports. Short and simple for a beginner, no type hints where they are not needed, no docstrings and no comments.

4. Step 4, the app and the evening program (Agent mode):
Step 4: create recipes/main.py with the app, title Recipe Service, and the router. And dinner.py outside of the package: it asks http://127.0.0.1:8000/recipes for recipes with at most 30 minutes, with requests and a timeout of 5 seconds, takes a random one, and prints the title, the minutes and the ingredients. If the list is empty, it says so. Short and simple for a beginner, no type hints where they are not needed, no docstrings and no comments.

Copilot trick, ask for the honest list (Ask mode):
Look at the package recipes with honest eyes. What is missing, before other people may use it on the internet? The five most important points, each in at most six words. No praise. Do not create a file, and do not run anything.

Your turn:
Add vegetarian, true or false, and let dinner.py ask for it.

Start the service from the folder above it: fastapi dev recipes/main.py
Then start dinner.py in a second terminal.

The finished programs are recipes/__init__.py, recipes/models.py, recipes/store.py, recipes/router.py, recipes/main.py and dinner.py in this folder.
```
