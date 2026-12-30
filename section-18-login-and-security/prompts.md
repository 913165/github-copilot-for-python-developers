# Login and Security: Copilot prompts

Copy a prompt, and paste it into the Copilot chat. Copilot can answer a little differently each time.

## Lecture 1: Introduction

```text
1. diary.py (Agent mode):
Create diary.py with FastAPI. A dictionary has three diary entries with the numbers 1 to 3, each with owner and text: Emma, Jack, Emma. GET /entries/{number} gives the entry, or 404. There is no login yet, I want to show the problem. Short and simple for a beginner, no docstrings and no comments.

2. The next step (Ask mode):
What is the difference between authentication and authorization? One example from an airport, at most three short sentences for a beginner. Do not change a file, and do not run anything.

Copilot trick, let Copilot be the stranger (Ask mode):
Think like a curious stranger who finds my diary.py on the internet. What can he do with it? At most three short points. No code. Do not change a file, and do not run anything.

Your turn:
Ask the question with the stranger, for one of your services.

The finished program is diary.py in this folder.
```

## Lecture 2: Your First Login

```text
1. gate.py (Agent mode):
Create gate.py with FastAPI and HTTPBasic. The user name and the password come from GATE_USER and GATE_PASSWORD in the file .env. A dependency check_gate compares both with secrets.compare_digest, and gives 401 with the header WWW-Authenticate if they are wrong. GET /secret says hello to the user, GET / is open for everybody. Short and simple for a beginner, no docstrings and no comments.

2. gate.py (Ask mode):
Why does gate.py use secrets.compare_digest, and not just ==? Two short sentences for a beginner. Do not change a file, and do not run anything.

3. The next step (Ask mode):
In check_gate I raise 401 without the header WWW-Authenticate. Now the browser does not ask for the password, it only shows the error. Why? Two short sentences for a beginner. Do not change a file, and do not run anything.

4. open_letter.py (Agent mode):
Create open_letter.py. It asks for the text of an Authorization header from HTTPBasic with input, takes the word Basic away, and prints the user name and the password that are in it. Short and simple for a beginner, no docstrings and no comments.

Your turn:
Lock a second address: which one word do you need?

The finished programs are gate.py and open_letter.py in this folder.
```

## Lecture 3: Hashing Passwords

```text
1. hashing.py (Agent mode):
Create hashing.py with pwdlib. It hashes the password blue-cat-77 two times with PasswordHash.recommended, prints both hashes, and then checks the right password and a wrong one against the first hash. At the end it prints how many milliseconds one check takes. Short and simple for a beginner, no docstrings and no comments.

2. hashing.py (Ask mode):
The two hashes in hashing.py come from the same password, but they are different. Why, and how can verify still work? Three short sentences for a beginner. Do not change a file, and do not run anything.

3. The next step (Ask mode):
My friend stores passwords with hashlib.sha256. He says, that is a hash too. Why is it a bad idea? Two short sentences for a beginner. Do not change a file, and do not run anything.

4. how_fast.py (Agent mode):
Create how_fast.py. It counts for one second, how many SHA-256 hashes my computer makes, and then for one second, how many Argon2 checks with pwdlib. Print both numbers. Short and simple for a beginner, no docstrings and no comments.

Copilot trick, cut the hash into pieces (Ask mode):
Explain this example hash to a beginner, part by part, in a small table: $argon2id$v=19$m=65536,t=3,p=4$c2FsdA$aGFzaA. At most six words for each part. Do not change a file, and do not run anything.

Your turn:
Change one letter, and compare the hashes.

The finished programs are hashing.py and how_fast.py in this folder.
```

## Lecture 4: Users in the Database

```text
1. club/models.py (Agent mode):
Now a package club, a small sports club with members. Step 1: club/models.py with SQLModel. The table User has id, name with 2 to 60 characters, email, unique, at most 120 characters, and password_hash. UserCreate is for the input, with name, email and password, 10 to 128 characters. UserPublic is for the answer, only id, name and email. Short and simple for a beginner, no docstrings and no comments.

2. club/security.py (Agent mode):
Step 2: club/security.py with pwdlib. Two functions: hash_password, and check_password for a password and a hash. Short and simple for a beginner, no docstrings and no comments.

3. club/main.py (Agent mode):
Step 3: club/main.py, title Sports Club, with get_session from db.py. POST /users saves a new user with the hashed password, status 201, and answers with UserPublic. An email that exists already gives 409. The email is saved in lower case. Use Annotated. Short and simple for a beginner, no docstrings and no comments.

4. The next step (Ask mode):
My POST /users has no response_model, and returns the User from the database. The answer contains password_hash. It is only a hash, so why is that bad? Two short sentences for a beginner. Do not change a file, and do not run anything.

Copilot trick, attack your own rule (Ask mode):
The password in my club needs at least 10 characters. Which three bad passwords are still allowed? And one better rule, in one short sentence. Do not change a file, and do not run anything.

Your turn:
A phone number: in which class?

Install it first, in your virtual environment: pip install "pwdlib[argon2]" "pydantic[email]"
The database plant_shop and the user plant_user come from setup.sql of the last section. Copy env_example.txt to a file with the name .env, and write your own values into it.
Make the table: python make_club.py
Start the club: fastapi dev club/main.py

The finished programs are db.py, env_example.txt, make_club.py, club/__init__.py, club/models.py, club/security.py and club/main.py in this folder.
```

## Lecture 5: Tokens with JWT

```text
1. token_test.py (Agent mode):
Create token_test.py with PyJWT. SECRET_KEY comes from the file .env. create_token makes a token for a user id, with sub as text and exp in 30 minutes. read_token gives the user id back. The program makes a token for the user 7, prints it, and prints what read_token gives. Short and simple for a beginner, no docstrings and no comments.

2. open_token.py (Agent mode):
Create open_token.py. It reads a token with input, and prints its first two parts as JSON, without the secret key, only with base64 and json. I want to show that everybody can read a token. Short and simple for a beginner, no docstrings and no comments.

3. The next step (Ask mode):
I changed one letter in the middle of the token, and read_token says InvalidSignatureError. Why can nobody change a token? Two short sentences for a beginner. Do not change a file, and do not run anything.

4. The next step (Ask mode):
After 30 minutes, read_token says ExpiredSignatureError: Signature has expired. Why do tokens have an end at all? Two short sentences for a beginner. Do not change a file, and do not run anything.

5. token_test.py (Ask mode):
Which errors of PyJWT can come from read_token in token_test.py? A table with three rows: the error, when it happens, and what I should do. At the end, one sentence about their common parent class. Do not change a file, and do not run anything.

Your turn:
A token for 5 seconds: which error do you get?

Install it first: pip install pyjwt

The finished programs are token_test.py and open_token.py in this folder.
```

## Lecture 6: Protecting an Endpoint

```text
1. club/security.py (Agent mode):
Step 4, the login of the club. In club/security.py add create_token and read_token, like in token_test.py. In club/main.py add POST /token with OAuth2PasswordRequestForm, the username is the email. The answer is access_token and token_type bearer. A wrong email and a wrong password give the same 401. A dependency current_user with OAuth2PasswordBearer reads the token and gives the User, or 401. GET /me gives the own UserPublic. Show both files. Short and simple for a beginner, no docstrings and no comments.

2. The next step (Ask mode):
Why does my login give the same answer for a wrong email and for a wrong password? Two short sentences for a beginner. Do not change a file, and do not run anything.

3. member.py (Agent mode):
Create member.py. It asks for email and password with input, gets a token from http://127.0.0.1:8000/token with requests, and prints the name from /me. If the login is wrong, it prints one friendly sentence. Short and simple for a beginner, no docstrings and no comments.

4. The next step (Ask mode):
I send my token to /me with the header Authorization, but I get 401 Not authenticated. My header is only the token. What is missing? One short sentence, and the right line for requests. Do not change a file, and do not run anything.

Your turn:
/me/name says hello, and the name.

The finished program is member.py in this folder.
```

## Lecture 7: Roles and Permissions

```text
1. club/main.py (Agent mode):
Step 5, roles. User gets a role, member or admin, member by default. The role must not be in UserBase or UserCreate, but it is in UserPublic. In club/main.py add a dependency require_admin, 403 for all others. GET /users gives all users, only for admins. DELETE /users/{user_id} only for admins, 204, 404 if missing, and 409 if an admin wants to delete himself. Show both files. Short and simple for a beginner, no docstrings and no comments.

2. The next step (Ask mode):
Why is it dangerous if the role is in UserCreate? Two short sentences for a beginner. Do not change a file, and do not run anything.

3. make_admin.py (Agent mode):
Create make_admin.py. It asks for an email with input, and makes this user an admin in the database, with the engine from db.py. If there is no such user, it says so. Short and simple for a beginner, no docstrings and no comments.

4. The next step (Ask mode):
What is the difference between 401 and 403 in my club? One short sentence for each. Do not change a file, and do not run anything.

Copilot trick, a table of the rights (Ask mode):
Write a table for my club: who may do what. The columns are stranger, member and admin, the rows are the addresses of club/main.py. Only yes or no. Do not change a file, and do not run anything.

Your turn:
An admin makes another admin. Can he take away his own role?

The files in the folder club are the versions from the end of the section.

The finished program is make_admin.py in this folder.
```

## Lecture 8: Common Security Mistakes

```text
1. bad_login.py (Agent mode):
For a review exercise I need a small bad example. Create bad_login.py, FastAPI with sqlite3 and the table users with email and password. It has five typical mistakes on purpose: the secret key is in the code, an f-string builds the SQL of the login, the password is saved as it is, the error says if the email exists or not, and GET /users shows everything to everybody. No comments that tell the mistakes. At most 45 lines. Short and simple for a beginner, no docstrings and no comments.

2. bad_login.py (Ask mode):
Review bad_login.py like a security expert. The five worst points, the most dangerous one first. A table with the line, the problem in at most eight words, and the repair in at most eight words. Do not change a file, and do not run anything.

3. bad_login.py (Ask mode):
In the login of bad_login.py somebody writes this as the email: ' OR '1'='1' --  What happens, and which one change stops it? Two short sentences for a beginner, and the repaired line. Do not change a file, and do not run anything.

4. good_login.py (Agent mode):
Create good_login.py, the repaired version of bad_login.py: the key from .env, a question mark in the SQL, pwdlib for the passwords, one error text for both cases, and no GET /users. Short and simple for a beginner, no docstrings and no comments.

5. login_limit.py (Agent mode):
Create login_limit.py. A function may_try(email) counts wrong logins in a dictionary: after 5 wrong ones in 60 seconds, it gives False. A function wrong_login(email) saves a wrong one. At the end, a small test with a loop of 7 tries. Only for one server, no library. Short and simple for a beginner, no docstrings and no comments.

Copilot trick, check the libraries, too (Ask mode):
Which tool looks for known security holes in my installed Python libraries? Only the two commands, install and run, and one short sentence. Do not change a file, and do not run anything.

Your turn:
The counter in good_login.py: 429, too many requests.

bad_login.py is a bad example for the review. Never use it.

The finished programs are bad_login.py, good_login.py and login_limit.py in this folder.
```

## Lecture 9: Case Study: Secure Bookings

```text
1. Step 1, the login in its own file (Agent mode):
The package bookings, the evening school, gets the login of the club. Step 1: move everything about the login from club/main.py into club/login.py: an APIRouter with POST /users, POST /token and GET /me, and also current_user and require_admin. club/main.py keeps only the app, the router, GET /users and DELETE /users/{user_id}. Show both files. Short and simple for a beginner, no docstrings and no comments.

2. Step 2, the models (Agent mode):
Step 2: bookings/models.py. A Booking has no guest_name and no email any more. It has course_id, and user_id as foreign key to user.id. A user can book a course only once, with a UniqueConstraint. BookingPublic for the answer has id, course_id and title of the course. Keep NaiveDatetime, Course, CourseBase and CoursePublic. The table user is in club/models.py, import it. Short and simple for a beginner, no docstrings and no comments.

3. Step 3, the rules (Agent mode):
Step 3: bookings/service.py. book(session, course_id, user) with the lock like before. cancel(session, booking_id, user): only the own booking, but an admin may cancel every booking. If the booking does not exist, or belongs to somebody else, raise LookupError with the same text. my_bookings(session, user) gives the own bookings together with the title of the course. No try. Short and simple for a beginner, no docstrings and no comments.

4. The next step (Ask mode):
In cancel, a booking of somebody else gives the same 404 as a booking that does not exist. Why not 403? Two short sentences for a beginner. Do not change a file, and do not run anything.

5. Step 4, the addresses (Agent mode):
Step 4: bookings/main.py with the login router from club/login.py. GET /courses is open for everybody. POST /courses only for admins. POST /courses/{course_id}/bookings, GET /my/bookings and DELETE /bookings/{booking_id} need a login. LookupError is 404, ValueError is 409. Short and simple for a beginner, no docstrings and no comments.

6. Step 5, the tests (Agent mode):
Step 5: test_secure.py with pytest, SQLite in the memory with StaticPool, and dependency_overrides for get_session. A helper login(client, name) registers a user, gets a token, and returns the header. Tests: no login gives 401, a member cannot make a course, Jack cannot cancel the booking of Emma, and Emma can cancel her own booking. To make an admin, change the role in the session. Short and simple for a beginner, no docstrings and no comments.

Copilot trick, one more question (Ask mode):
Is my evening school ready for the internet? Look at the packages bookings and club. The four most important things that are still missing, each at most eight words. Do not change a file, and do not run anything.

7. rush.py (Agent mode):
Create rush.py for the evening school. Ten members, member1@example.com to member10@example.com, join with POST /users and log in with POST /token. An email that already exists is fine. Then all ten book the course number 1 at the same moment, with ThreadPoolExecutor and a Barrier, with requests. At the end it prints how many got a seat, and how many got 409. Short and simple for a beginner, no docstrings and no comments.

8. The repair in db.py (Ask mode):
My book function locks the course with with_for_update, and then counts the bookings with a normal select. But the login has already read the user in the same session, so MySQL counts an old snapshot, and too many people get a seat. Is there a repair with one line in db.py, so that service.py stays as it was? Two short sentences for a beginner and the line. Do not change a file, and do not run anything.

Your turn:
A member leaves the club. What happens to his bookings?

The tables course and booking are new. Delete the old ones from the last section first.
Make the tables: python make_school.py
Start the school: fastapi dev bookings/main.py
Make an admin with make_admin.py, and make course number 1 on the docs page.
Then start rush.py in a second terminal.
Start the tests: pytest test_secure.py

The finished programs are club/login.py, bookings/__init__.py, bookings/models.py, bookings/service.py, bookings/main.py, make_school.py, test_secure.py and rush.py in this folder.
```
