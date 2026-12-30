# FastAPI with a Database: Copilot prompts

Copy a prompt, and paste it into the Copilot chat. Copilot can answer a little differently each time.

## Lecture 1: Introduction

```text
1. first_look.py (Agent mode):
Create first_look.py. It shows SQLModel for the first time, with a SQLite database in the memory. A table Plant has id, name and price. Save three plants: Fern 12.50, Cactus 6, Orchid 24. Then print all plants that cost less than 15, the cheapest first. Short and simple for a beginner, no docstrings and no comments.

2. first_look.py (Ask mode):
In first_look.py I want to see the SQL that SQLModel sends to the database. Which one word do I add? Show only the changed line. Do not change a file, and do not run anything.

3. first_look.py (Ask mode):
In first_look.py I wrote .where(Plant.price > 5 and Plant.price < 15), and I get: TypeError: Boolean value of this clause is not defined. Why, and how do I write it? Two short sentences for a beginner. Do not change a file, and do not run anything.

Copilot trick, you know SQL already (Ask mode):
Translate this SQL into SQLModel, for the table Plant: SELECT * FROM plant WHERE name LIKE 'C%' OR price > 20 ORDER BY price DESC LIMIT 5. Show only the statement. Do not change a file, and do not run anything.

Your turn:
Add a Rose for 9, print only the plants over 10.

Install it first, in your virtual environment: pip install sqlmodel

The finished program is first_look.py in this folder.
```

## Lecture 2: Connecting the Database

```text
1. db.py (Agent mode):
Create db.py for a plant shop with SQLModel and MySQL. DB_USER and DB_PASSWORD come from the file .env with python-dotenv, the host is localhost, the database is plant_shop, the driver is mysql+mysqlconnector. Build the address with URL.create. The engine uses pool_pre_ping. A function get_session gives a session with yield, for FastAPI. Short and simple for a beginner, no docstrings and no comments.

2. db.py (Ask mode):
Why does get_session in db.py use yield, and not return? Two short sentences for a beginner. Do not change a file, and do not run anything.

3. plant_api.py (Agent mode):
Create plant_api.py with FastAPI, title Plant Shop. GET /health sends SELECT 1 with the session from db.py, and returns database: ok. Use Annotated and Depends. Short and simple for a beginner, no docstrings and no comments.

4. The next step (Ask mode):
My password is fern@2026. I wrote the address of the database as a normal f-string, and I get: Can't connect to MySQL server on '2026@localhost:3306'. With URL.create it works. Why? Two short sentences for a beginner. Do not change a file, and do not run anything.

Copilot trick, build a doctor (Agent mode):
Create doctor.py. It checks the database of my plant shop step by step: is there a .env with DB_USER and DB_PASSWORD, does the MySQL server on localhost port 3306 answer, does the login work, does the database plant_shop exist. For each step it prints ok, or what I have to do. It stops at the first problem. Use mysql.connector. Short and simple for a beginner, no docstrings and no comments.

Your turn:
Stop the MySQL service, run the doctor.

Install it first, in your virtual environment: pip install "fastapi[standard]" sqlmodel mysql-connector-python python-dotenv
Run setup.sql one time in the MySQL client. Copy env_example.txt to a file with the name .env, and write your own password into it.
Start the service: fastapi dev plant_api.py

The finished programs are setup.sql, env_example.txt, db.py, plant_api.py and doctor.py in this folder.
```

## Lecture 3: Your First Table Model

```text
1. models.py (Agent mode):
Create models.py with SQLModel. PlantBase has name with 2 to 60 characters, unique, price greater than 0 with 2 decimal places as Decimal, and stock, 0 by default and never negative. The table Plant takes everything from PlantBase, and adds the id. Short and simple for a beginner, no docstrings and no comments.

2. Make it shorter, in the same chat (Agent mode):
models.py is too much for me. Remove the CheckConstraints, the web service will check the values. And the price needs at most 8 digits. Short and simple for a beginner, no docstrings and no comments.

3. make_tables.py (Agent mode):
Create make_tables.py. It imports the models, creates all tables with the engine from db.py, and prints the names of the tables. Short and simple for a beginner, no docstrings and no comments.

4. models.py (Ask mode):
In models.py I forgot table=True for Plant. create_all runs without an error, but there is no table. Why? Two short sentences for a beginner. Do not change a file, and do not run anything.

5. models.py (Ask mode):
I added a field sunny: bool to Plant in models.py and ran make_tables.py again. No error, but the table in MySQL has no column sunny. Why? Two short sentences for a beginner. Do not change a file, and do not run anything.

Copilot trick, show my class as SQL (Ask mode):
Show the table Plant from models.py as a CREATE TABLE statement for MySQL. Only the SQL, nothing else. Do not change a file, and do not run anything.

Your turn:
Customer with name and unique email, then describe it.

models.py, plants.py and shop.py are the versions from the end of the section.

The finished programs are models.py and make_tables.py in this folder.
```

## Lecture 4: Saving and Reading Data

```text
1. plants.py (Agent mode):
Create plants.py with an APIRouter, prefix /plants, tag plants, for the models in models.py and the session from db.py. POST saves a PlantBase as a new Plant, status 201. GET gives all plants. GET, PATCH and DELETE for /plants/{plant_id}, DELETE with 204. One dependency find_plant gives the plant, or 404. For PATCH add a class PlantChange to models.py, all fields optional. A name that exists already gives 409. Use Annotated. Short and simple for a beginner, no docstrings and no comments.

2. shop.py (Agent mode):
Create shop.py with the app, title Plant Shop, and the router from plants.py. Short and simple for a beginner, no docstrings and no comments.

3. plants.py (Ask mode):
In plants.py, what does session.refresh do after the commit? Two short sentences for a beginner. Do not change a file, and do not run anything.

4. The next step (Ask mode):
I forgot session.commit() in my POST. The answer was 201 and looked perfect, but the plant is not in the database. Why? Two short sentences for a beginner. Do not change a file, and do not run anything.

Copilot trick, the nasty customer (Ask mode):
Give me five nasty bodies for POST /plants, that a real person could send by mistake. The body has only name, price and stock. A table with two columns: the JSON in one line, and the status code I should get. The first plant in the shop is Fern. Do not change a file, and do not run anything.

Your turn:
Three more plants, then rename the Cactus to Fern.

Start the shop: fastapi dev shop.py

The finished programs are plants.py and shop.py in this folder.
```

## Lecture 5: Relationships

```text
1. models.py (Agent mode):
Add a table Grower to models.py. A grower has name with 2 to 60 characters, unique, and city. Every plant belongs to one grower: grower_id in PlantBase as foreign key, and a Relationship on both sides with back_populates. Also add GrowerWithPlants for the answer, a grower with id and the list of his plants. Short and simple for a beginner, no docstrings and no comments.

2. growers.py (Agent mode):
Create growers.py with an APIRouter, prefix /growers, tag growers. POST saves a GrowerBase, status 201. GET gives all growers. GET /growers/{grower_id} gives a GrowerWithPlants, or 404. Use the same style as plants.py, but without the check for a double name. Short and simple for a beginner, no docstrings and no comments.

3. plants.py (Agent mode):
Somebody sends a plant with grower_id 99, and there is no grower 99. MySQL says error 1452, and my web service answers 500. Change only the function save_plant in plants.py, so that the answer is 404, Grower not found. Show only this function, no comments.

4. The next step (Ask mode):
Can I delete a grower who still has plants in my database? What happens? Two short sentences for a beginner. Do not change a file, and do not run anything.

Your turn:
A second grower gets the Cactus, with PATCH.

The finished program is growers.py in this folder.
```

## Lecture 6: Pages and Sorting

```text
1. seed.py (Agent mode):
Create seed.py. It deletes all plants and growers, and saves 3 growers with invented English names and 60 plants with random prices from 3 to 80 and random stock. Every plant name is a color and a plant, for example Red Rose, and all names are different. Use random with seed 7, so that it is always the same. Short and simple for a beginner, no docstrings and no comments.

2. plants.py (Agent mode):
Change only list_plants in plants.py. New query values: search for a part of the name, sort with only name or price, offset from 0, and limit from 1 to 50, 10 by default. The answer has total, the number of all plants that fit, and items, the plants of this page. Use Annotated, Query and Literal. Show the imports and the function, no comments.

3. The next step (Ask mode):
In my list of plants I used offset and limit, but I forgot order_by. One plant was on page 1 and also on page 2. Why? Two short sentences for a beginner. Do not change a file, and do not run anything.

4. The next step (Ask mode):
A page with a small price shows plants with the same price. Sorted only by price, can they still jump between the pages? How do I fix the order_by line? One short sentence and the line. Do not change a file, and do not run anything.

Copilot trick, a table for the web team (Ask mode):
My web team wants to use GET /plants of the plant shop, but they do not want to read Python. Write a table for them with what they want, and the address: the first page, the second page, the cheapest first, and all roses. Do not change a file, and do not run anything.

Your turn:
Max_price: only the plants that cost less.

The finished program is seed.py in this folder.
```

## Lecture 7: Changing Tables with Alembic

```text
1. migrations/env.py (Agent mode):
I ran alembic init migrations. Which lines do I change in migrations/env.py, so that Alembic takes the engine from db.py and the tables from models.py? Show only the changed lines, short, no comments.

2. The next step (Ask mode):
alembic upgrade head stops with NameError: name sqlmodel is not defined, in the file of my first migration. What do I add, so that this one works, and every new migration too? Two short sentences for a beginner. Do not change a file, and do not run anything.

3. models.py (Ask mode):
In models.py I renamed stock to amount. alembic revision --autogenerate wrote: op.add_column amount, and op.drop_column stock. What happens to my numbers? Two short sentences for a beginner. Do not change a file, and do not run anything.

Copilot trick, the strict colleague (Ask mode):
Look at this migration like a strict colleague: def upgrade(): op.add_column("plant", sa.Column("sku", sa.String(20), nullable=False, unique=True)). The table has 60 plants already. What goes wrong? At most three short points. Do not change a file, and do not run anything.

Your turn:
A phone number for every grower, it can be empty.

Install it first: pip install alembic
New tables: alembic upgrade head
Then the test data: python seed.py

The finished programs are alembic.ini, migrations/README, migrations/env.py, migrations/script.py.mako, migrations/versions/first_tables.py and migrations/versions/add_sunny.py in this folder.
```

## Lecture 8: Testing the API

```text
1. conftest.py (Agent mode):
Create conftest.py for pytest. The tests of my plant shop use a SQLite database in the memory, with StaticPool, and not MySQL. A fixture session makes the tables and gives a session. A fixture client gives a TestClient for the app in shop.py, where get_session is replaced with dependency_overrides, and cleans up at the end. Short and simple for a beginner, no docstrings and no comments.

2. test_plants.py (Agent mode):
Create test_plants.py with four tests for my plant shop, with the fixture client. A helper make_grower saves a grower and returns his id. Test: a new plant gets 201 and an id, a missing plant gives 404, a price of 0 gives 422, and after a delete the plant is gone. Short and simple for a beginner, no docstrings and no comments.

3. test_plants.py (Agent mode):
Write one more test for test_plants.py: the same plant name two times gives 409. Use make_grower. Show only the new test, no comments.

4. plants.py (Ask mode):
My test for a double plant name expects 409, but with SQLite in the memory it crashes with IntegrityError: UNIQUE constraint failed. With MySQL it works. Why? Two short sentences for a beginner. Look at save_plant in plants.py. Do not change a file, and do not run anything.

5. plants.py (Agent mode):
My test for a double plant name fails with SQLite, because save_plant in plants.py looks for the number 1062 of MySQL. Make save_plant work with both: before the commit, look for a plant with the same name but another id, with session.no_autoflush, and answer 409. Keep the try with the check for 1452. No other checks. Show only this function, no comments.

Copilot trick, ask what is missing (Ask mode):
Which three important cases of my plant shop have no test yet? At most eight words for each. Do not change a file, and do not run anything.

Your turn:
Write one test from the list of Copilot alone.

Install it first: pip install pytest httpx
Start the tests: pytest test_plants.py

The finished programs are conftest.py and test_plants.py in this folder.
```

## Lecture 9: Case Study: Course Bookings

```text
1. Step 1, the models (Agent mode):
Create a package bookings, a school for evening courses, step by step. Step 1: bookings/models.py with SQLModel. Course has title with 3 to 80 characters, start as datetime, and seats from 1 to 100. Booking belongs to a course, and has the name of the guest with 2 to 60 characters and an email with at most 120 characters. The same email can book a course only once: a UniqueConstraint with a name. CourseBase and BookingBase for the input, CoursePublic for the answer with id and free. Short and simple for a beginner, no docstrings and no comments.

2. Step 2, the rules (Agent mode):
Step 2: bookings/service.py. The function free_seats counts the free seats of a course with func.count. The function book saves a booking: it locks the course with with_for_update, so that two people never get the last seat. It looks for the same email with a normal select. No course: raise LookupError. Full, or the same email again: raise ValueError with a friendly text. No try. Short and simple for a beginner, no docstrings and no comments.

3. Step 3, the addresses (Agent mode):
Step 3: bookings/main.py, title Evening School, with get_session from db.py. POST /courses, GET /courses with only the future courses, sorted by start, each with free. POST /courses/{course_id}/bookings uses book from service.py: LookupError is 404, ValueError is 409. DELETE /bookings/{booking_id}, 204 or 404. Use Annotated. Short and simple for a beginner, no docstrings and no comments.

4. The error with the time zone, in the same chat (Agent mode):
POST /courses gives 500, and the last line in the terminal is: ValueError: Datetime values must have timezone information. Use datetime.now(timezone.utc), or annotate the field with NaiveDatetime for naive storage. My school is only in one city. Repair bookings/models.py in the simplest way. Show only the changed lines, no comments.

5. Step 4, the rush (Agent mode):
Step 4: rush.py, outside of the package. It makes a course with 3 seats over http://127.0.0.1:8000, starts tomorrow, and then 10 guests book it at the same time, with a ThreadPoolExecutor and requests. At the end it prints how many got a seat, and how many got a 409. Short and simple for a beginner, no docstrings and no comments.

6. service.py (Ask mode):
In service.py I remove with_for_update, and run rush.py. Now more than 3 guests get a seat. Why? Two short sentences for a beginner. Do not change a file, and do not run anything.

Copilot trick, look at it like a customer (Ask mode):
Look at the package bookings like a customer of the school. What do I miss? Four ideas, each at most eight words. Do not change a file, and do not run anything.

Your turn:
A waiting list, the answer is the place in the line.

Make the tables: python make_school.py
Start the school: fastapi dev bookings/main.py
Then start rush.py in a second terminal.

The finished programs are make_school.py, bookings/__init__.py, bookings/models.py, bookings/service.py, bookings/main.py and rush.py in this folder.
```
