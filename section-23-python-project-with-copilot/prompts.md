# Python Project with Copilot: Copilot prompts

Copy a prompt, and paste it into the Copilot chat. Copilot can answer a little differently each time.

## Lecture 1: Introduction and Plan

```text
1. Five questions (Ask mode):
We build a small Python project, Tool Shed: the people of a street lend tools to each other, a drill, a ladder, a lawn mower. FastAPI, SQLModel, Python 3.15, SQLite on the laptop, MySQL on the server. Which five questions do you have for me, before we build it? Only questions about the rules of lending, one short line for each. Do not change a file, and do not run anything.

2. The plan (Ask mode). First type README.md yourself:
# Tool Shed

The people of a street lend tools to each other.

## First version

- See all tools, and what is free
- Borrow a tool, and bring it back
- A login

## Later

- Reserve a tool

Then ask:
My answers: a tool can be lent to one person at a time. A loan is 14 days. One person can have at most 3 tools. The owner can also be a member who borrows. Nobody pays. Only an admin can delete a member. Make a plan in at most six small steps, one line for each, so that we can test after every step. Do not change a file, and do not run anything.

3. The files (Ask mode):
Which files does the package shed need? Show only the tree, with one short comment for each: settings, db, models, services, security, main and the web page. At most ten lines. Do not change a file, and do not run anything.

4. The rules of the project (Agent mode):
Write .github/copilot-instructions.md for Tool Shed: FastAPI, SQLModel, Python 3.15, package shed. Rules: type hints, the lending rules live only in shed/services.py, today is always a parameter, no secret in the code, every rule has a test in test_shed.py. Checks: ruff check . and python -m pytest. At most 12 lines.

Your turn:
What could your street, your club or your family share?

The code folder has the finished version of the whole project, after lecture 9.

The folder dot-github is the folder .github of the project, with a name that you can see. Copy it into your project, and call it .github

The finished programs are shed/__init__.py and dot-github/copilot-instructions.md in this folder.
```

## Lecture 2: The Database

```text
1. shed/models.py (Agent mode):
Write shed/models.py with SQLModel. Member: id, name, email unique, password_hash, is_admin false. Tool: id, name, description, owner_id. Loan: id, tool_id, member_id, borrowed_on and due_on as dates, returned_on is a date or None. With foreign keys and indexes where they help. Short and simple for a beginner, with type hints, no docstrings and no comments. Do not run it. Show the whole code in your answer.

2. Why a loan has its own table (Ask mode):
Why does a loan have its own table, and is not only a column borrower in the table Tool? Two short sentences. Do not change a file, and do not run anything.

3. shed/settings.py and shed/db.py (Agent mode):
Write shed/settings.py with pydantic-settings: database_url with the default sqlite:///shed.db, secret_key as SecretStr, loan_days 14, max_loans 3, the file .env. And shed/db.py with the engine, make_tables() and get_session(). SQLite needs check_same_thread False, MySQL must work too, with isolation level READ COMMITTED only for MySQL. Short and simple for a beginner, with type hints, no docstrings and no comments. Do not run it. Show the whole code in your answer.

4. fill_shed.py (Agent mode):
Write fill_shed.py: it makes the tables, and if there is no member yet, it adds three members, Emma, Noah and Olivia, with an email and an empty password_hash, and four tools: Drill and Ladder of Emma, Lawn mower of Noah, Pressure washer of Olivia. At the end it prints how many members and tools there are. Short and simple for a beginner, with type hints, no docstrings and no comments. Do not run it. Show the whole code in your answer.

Without Copilot. Type .env yourself, and run it:
SECRET_KEY=tool-shed-secret-only-for-my-laptop-7301

Your turn:
Draw your own drawers. Which one connects the other two?

Install it first: pip install -r requirements.txt pytest ruff
Copy env_example.txt to a file with the name .env. On your laptop, only the line SECRET_KEY is needed.
Then: python fill_shed.py
The finished fill_shed.py also gives everybody the password garden-gate-7 (lecture 5).

The finished programs are shed/models.py, shed/settings.py, shed/db.py, fill_shed.py and env_example.txt in this folder.
```

## Lecture 3: The Services

```text
1. shed/services.py (Agent mode):
Write shed/services.py. An exception ShedError(message). Functions, all with a session: list_tools(session) gives every tool together with is_free; borrow_tool(session, member_id, tool_id, today) makes a loan, but not if the tool does not exist, if it is lent already, or if the member already has settings.max_loans open loans; return_tool(session, member_id, tool_id, today) only for the person who borrowed it; overdue_loans(session, today). The date today is always a parameter. Short and simple for a beginner, with type hints, no docstrings and no comments. Do not run it. Show the whole code in your answer.

2. Why today is a parameter (Ask mode):
Why is today a parameter in our functions, and not date.today() inside? One short sentence, with the test in mind. Do not change a file, and do not run anything.

3. try_shed.py (Agent mode):
Write try_shed.py, a small program that tries our services without a web page: Noah borrows the Drill, then Olivia wants the Drill too and gets the error message, then Noah brings it back, and then Olivia gets it. Print one line for every step. It uses the database from fill_shed.py, the members are found by their name. Short and simple for a beginner, with type hints, no docstrings and no comments. Do not run it. Show the whole code in your answer.

4. What did we forget? (Ask mode):
Which three special cases of lending did we forget in services.py? One short line for each. Do not change a file, and do not run anything.

Your turn:
Change max_loans to 1. And Noah borrows two tools. What does Mister Harris say?

Start it with an empty shed: delete shed.db, then python fill_shed.py, and then python try_shed.py

The finished programs are shed/services.py and try_shed.py in this folder.
```

## Lecture 4: The API

```text
1. shed/main.py (Agent mode):
Write shed/main.py, the web service, still without a login: member_id is a query parameter for now. make_tables() in the lifespan. GET /tools gives id, name, description and is_free. POST /tools?member_id= adds a tool with name and description, 201. POST /tools/{tool_id}/borrow?member_id= and POST /tools/{tool_id}/return?member_id= use our services and give the loan. GET /loans/overdue gives the overdue loans. A ShedError becomes 409 with its message, in one exception handler. The input and output models ToolCreate and ToolPublic are in shed/models.py. Short and simple for a beginner, with type hints, no docstrings and no comments. Do not run it. Show the whole code in your answer.

2. 404 or 409? (Ask mode):
In Tool Shed, is 409 the right status code for a tool that does not exist? One short sentence, and which small change in services.py and main.py do you suggest? Only in words. Do not change a file, and do not run anything.

3. The small change (Agent mode):
Make this small change: in services.py a class NotFoundError(ShedError), used if the member or the tool does not exist. In main.py the handler of ShedError answers 404 for a NotFoundError, and 409 for all other ones.

Your turn:
A tool with an empty name, is that possible? A name needs two letters!.

Start it: fastapi dev shed/main.py

The finished program is shed/main.py in this folder.
```

## Lecture 5: Login and Roles

```text
1. shed/security.py (Agent mode):
Now the login. Write shed/security.py: hash_password and check_password with pwdlib (PasswordHash.recommended()), make_token(member_id) with PyJWT, HS256, 60 minutes, the key settings.secret_key, and the dependencies get_current_member, with OAuth2PasswordBearer(tokenUrl='token'), 401 if the token is wrong or old, and get_admin, 403 if the member is no admin. At the end the two short names CurrentMember and AdminMember with Annotated. Short and simple for a beginner, with type hints, no docstrings and no comments. Do not run it. Show the whole code in your answer.

2. The login in shed/main.py (Agent mode):
Change shed/main.py for the login: POST /signup with name, email and password gives id and name, 201, and 409 if the email is taken. POST /token with OAuth2PasswordRequestForm, the username is the email, gives access_token and token_type, 401 if it is wrong. The endpoints to add, borrow and return a tool use CurrentMember and no member_id any more. GET /loans/overdue is only for AdminMember. DELETE /members/{member_id} is only for AdminMember, 404 if there is no member, 409 if there are open loans. SessionDep is a short name in shed/db.py. Short and simple for a beginner, with type hints, no docstrings and no comments. Do not run it. Show the whole code in your answer.

3. Passwords for the people in fill_shed.py (Agent mode):
Give every person in fill_shed.py the password garden-gate-7, as a hash, and a short description to every tool.

4. make_admin.py (Agent mode):
Write make_admin.py for Tool Shed: python make_admin.py emma@example.com makes this member an admin, with a clear message if the email does not exist. Short and simple for a beginner, with type hints, no docstrings and no comments. Do not run it. Show the whole code in your answer.

5. Three attacks (Ask mode):
Which three attacks should I try by hand on Tool Shed, now that it has a login? One short line for each, with what must happen. Do not change a file, and do not run anything.

Your turn:
Sign up a new member, and try to see the late loans.

The finished programs are shed/security.py and make_admin.py in this folder.
```

## Lecture 6: A Simple Web Page

```text
1. shed/static/index.html (Agent mode):
Write shed/static/index.html, one simple page without a framework: a login form with email and password, a list of all tools with a button Borrow if the tool is free and the text lent if it is not, and one line for messages. JavaScript with fetch: POST /token, GET /tools, POST /tools/{id}/borrow. The token stays in a variable. Names and descriptions are written with textContent. A little CSS, readable on a phone. Then add the two lines to shed/main.py, that show the page at /.

2. textContent or innerHTML? (Ask mode):
Why do we use textContent and not innerHTML for the name of a tool? Show a dangerous name of a tool as an example. Two short sentences. Do not change a file, and do not run anything.

3. A nicer page (Agent mode):
Make the page shed/static/index.html a bit nicer, only with CSS: every tool is a card with round corners, the button is green, the word Lent is grey, no bullet points, a light background. The HTML and the script stay the same.

Your turn:
The button for bringing a tool back. The service can do it already!.

The finished program is shed/static/index.html in this folder.
```

## Lecture 7: Tests

```text
1. test_shed.py (Agent mode):
Write test_shed.py with pytest. SECRET_KEY and DATABASE_URL are set with os.environ before the import of shed, a fresh SQLite file in tmp for every test run, and a fixture client with empty tables for every test. A small helper login(client, name) signs up a member and gives the header with the token. Tests: a lent tool gives 409, the fourth loan gives 409, only the borrower can return a tool, without a token borrow gives 401, a normal member gets 403 for /loans/overdue, and overdue_loans with a date 15 days later finds one loan. Short and simple for a beginner, with type hints, no docstrings and no comments. Do not run it. Show the whole code in your answer.

2. The warning (Agent mode):
pytest shows this warning: InsecureKeyLengthWarning: The HMAC key is 27 bytes long, which is below the minimum recommended length of 32 bytes for SHA256. What does it mean, and which line in test_shed.py do I change? Two short sentences.

3. The workflow (Agent mode):
Write .github/workflows/tests.yml for Tool Shed: at every push and pull request, Python 3.15 with pip cache, pip install -r requirements.txt pytest ruff, ruff check ., python -m pytest.

Your turn:
The same email signs up two times. Which number do you expect?

Start the tests: python -m pytest
workflow_tests.yml belongs into the folder .github/workflows of your project, with the name tests.yml

The finished programs are test_shed.py and workflow_tests.yml in this folder.
```

## Lecture 8: Docker and Going Live

```text
1. The four files for Docker (Agent mode):
Now Docker for Tool Shed. Four files: requirements.txt with fastapi[standard], sqlmodel, pydantic-settings, mysql-connector-python, pwdlib[argon2], pyjwt; .dockerignore; Dockerfile with python:3.15-slim, port 8000, not as root, fastapi run shed/main.py; and compose.yaml with the services app and db (mysql:9.7, database shed, user shed_user, a volume, a healthcheck with mysqladmin ping), the passwords from .env as DB_PASSWORD, DB_ROOT_PASSWORD and SECRET_KEY, and app waits until db is healthy.

2. The missing file (Agent mode). First type .env yourself:
SECRET_KEY=copper-river-74-blue-window-19-paper-boat
DB_PASSWORD=seven-red-kites
DB_ROOT_PASSWORD=old-harbor-bench-3

Then ask:
docker compose exec app python make_admin.py emma@example.com says: python: can't open file '/app/make_admin.py': No such file or directory. Why, and which line do I add to my Dockerfile?

3. Five checks (Ask mode):
I want to put Tool Shed on my small Linux server with docker compose. Which five things do I check before I tell the street the address? One short line for each. Do not change a file, and do not run anything.

Your turn:
Delete the password from your .env, and start. Which sentence do you see?

Give dockerignore_example.txt the name .dockerignore, and write your own secrets into .env
Then: docker compose up -d

The finished programs are Dockerfile, compose.yaml, dockerignore_example.txt and requirements.txt in this folder.
```

## Lecture 9: Review with Copilot

```text
1. The review (choose Reviewer) (Ask mode):
Look at our whole project Tool Shed: models, services, security, main and the page. At most five points, the most important first, with the file and a small repair in words. No talk about style. Do not change a file, and do not run anything.

2. two_clicks.py (Agent mode):
Write two_clicks.py for Tool Shed: it makes a new tool, and then 10 threads try to borrow it for Noah and Olivia at the same moment, with a Barrier, every thread with its own Session and an open connection before the barrier. At the beginning it deletes the open loans of Noah and Olivia, so that I can run it again and again. At the end it prints how many loans this tool has now. It uses borrow_tool from shed.services. Short and simple for a beginner, with type hints, no docstrings and no comments. Do not run it. Show the whole code in your answer.

3. The lock (Agent mode):
Repair the race in borrow_tool: two people click Borrow at the same moment, and both get the Drill. The row of the tool should be locked with with_for_update() before we look for an open loan. And the row of the member, so that nobody gets a fourth tool. SQLite ignores it, MySQL does it.

4. One question for the list (Agent mode):
list_tools in services.py asks the database one more time for every tool. With 200 tools, these are 201 questions. Write it with one single question.

5. ruff (Ask mode):
For Tool Shed: ruff check . finds 12 small things, for example UP017 datetime.UTC alias, UP045 Optional, I001 import order. Should I repair them one by one or with one command, and how do I know that nothing is broken? Two short sentences. Do not change a file, and do not run anything.

6. The import that looks useless (Agent mode):
ruff wants to delete this line in shed/db.py, because it is unused: from shed.models import Loan, Member, Tool. What happens to make_tables(), if the line is gone, and how do I keep it?

Your turn:
Build your own Tool Shed. Books, games, seats in a car!.

two_clicks.py needs MySQL. SQLite does not know these locks. Write the address into DATABASE_URL first.
look_tables.py shows the tables that SQLModel knows.

The finished programs are two_clicks.py and look_tables.py in this folder.
```
