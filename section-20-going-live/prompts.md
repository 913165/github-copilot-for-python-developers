# Going Live: Copilot prompts

Copy a prompt, and paste it into the Copilot chat. Copilot can answer a little differently each time.

## Lecture 1: Introduction

```text
1. lunch/settings.py (Agent mode):
Create the package lunch with four files. lunch/settings.py: Settings with pydantic-settings, app_name is Lunch Club, database_url is sqlite:///lunch.db, reads .env. lunch/models.py: OrderCreate with name and dish, and the table LunchOrder with id and created. lunch/db.py: engine from the settings, get_session. lunch/main.py: the tables are made at the start with lifespan, GET /health gives status ok, POST /orders saves an order, GET /orders gives all. Short and simple for a beginner, no docstrings and no comments. Do not run it. Show the whole code in your answer.

2. dev or run? (Ask mode):
What is the difference between fastapi dev and fastapi run? One short sentence for each. Do not change a file, and do not run anything.

3. What changes, when it goes live? (Ask mode):
My web service runs on my computer with fastapi dev. What changes when it goes live on a server? Five short points, at most eight words each. Do not change a file, and do not run anything.

Your turn:
Fastapi run, and open it on your phone in the same network.

Install it first, in your virtual environment: pip install "fastapi[standard]" sqlmodel pydantic-settings mysql-connector-python
Start it: fastapi run lunch/main.py
The files in the folder lunch are the versions from the end of the section, so you also need the SECRET_KEY from lecture 2.

The finished programs are lunch/__init__.py, lunch/settings.py, lunch/models.py, lunch/db.py and lunch/main.py in this folder.
```

## Lecture 2: Secrets and Settings

```text
1. lunch/settings.py (Agent mode):
lunch/settings.py gets a secret_key without a default value, as SecretStr. Show me also the one line that reads the real value. Short and simple for a beginner, no docstrings and no comments. Do not run it. Show the whole code in your answer.

2. Why the error is good (Ask mode):
I start the app without SECRET_KEY, and pydantic says: 1 validation error for Settings, secret_key, Field required. Why is that good, before the app is live? Two short sentences. Do not change a file, and do not run anything.

3. A good key (Ask mode):
How do I make a good secret_key with Python in the terminal? Only one command and one short sentence. Do not change a file, and do not run anything.

4. show_settings.py (Agent mode):
Create show_settings.py. It imports settings from lunch.settings, prints the settings, and then prints how many letters the secret_key has, not the key. Short and simple for a beginner, no docstrings and no comments. Do not run it. Show the whole code in your answer.

5. Which place is stronger? (Ask mode):
Which comes first in pydantic-settings, if APP_NAME is in the file .env, in the environment of the server, and in the code? One short sentence, the strongest first. Do not change a file, and do not run anything.

6. What belongs where? (Ask mode):
Which settings of my lunch app belong in .env, and which ones can stay in the code? A table with four rows: setting, place, why. The settings are app_name, database_url, secret_key and debug. Do not change a file, and do not run anything.

7. The worst case (Ask mode):
I have pushed my file .env with the real password to GitHub. I delete the file in a new commit. Is everything fine now? Three short sentences, what I must do. Do not change a file, and do not run anything.

Your turn:
A setting last_order, 10:00. After this time, nobody can order.

Copy env_example.txt to a file with the name .env, and write your own values into it. On your laptop, only the line SECRET_KEY is needed.

The finished programs are show_settings.py and env_example.txt in this folder.
```

## Lecture 3: Logging

```text
1. lunch/log.py (Agent mode):
The app needs logging. Create lunch/log.py with a function setup_logging: messages with time, level and name go to the console and into the file logs/lunch.log, at most 1 MB per file and three old files. The folder logs is made if it is missing. Short and simple for a beginner, no docstrings and no comments. Do not run it. Show the whole code in your answer.

2. lunch/main.py (Agent mode):
Now use it in lunch/main.py: call setup_logging at the start, a logger with the name lunch. POST /orders logs an info with the id and the dish, but not the name of the person. A middleware logs the method, the path, the status and the time in milliseconds of every request. Add GET /report: the number of orders divided by the number of different dishes. Short and simple for a beginner, no docstrings and no comments. Do not run it. Show the whole code in your answer.

3. What is never in a log? (Ask mode):
What should never be in a log file of my lunch app? Four short points. Do not change a file, and do not run anything.

4. The traceback in the file (Agent mode):
The file logs/lunch.log only says: GET /report 500 6.86 ms. The traceback is only in the console, not in the file. Repair the middleware log_request, so that an error comes into the log file with its traceback, with logger.exception. Short and simple for a beginner, no docstrings and no comments. Do not run it. Show the whole code in your answer.

5. The repair (Agent mode):
My log says: File "lunch/main.py", in report: return {"orders_per_dish": len(orders) / len(dishes)} ZeroDivisionError: division by zero. Repair the function report. Short and simple for a beginner, no docstrings and no comments. Do not run it. Show the whole code in your answer.

Your turn:
Longer than one second? Then write a warning.

The finished program is lunch/log.py in this folder.
```

## Lecture 4: Packing the App with Docker

```text
1. Image and container (Ask mode):
What is the difference between an image and a container? One everyday example, two short sentences. Do not change a file, and do not run anything.

2. Dockerfile, .dockerignore and requirements.txt (Agent mode):
Now I pack the app with Docker. Create three files: requirements.txt with fastapi[standard], sqlmodel, pydantic-settings and mysql-connector-python; .dockerignore with .venv, .env, logs, __pycache__, .git and *.db; and a Dockerfile with python:3.15-slim, folder /app, first only requirements.txt and pip install without cache, then the folder lunch, a user app who is not root and who owns /app, port 8000, and fastapi run at the end. Short and simple for a beginner, no docstrings and no comments. Do not run it. Show the whole code in your answer.

3. Why this order? (Ask mode):
Why does my Dockerfile copy requirements.txt first, and the folder lunch only later? Two short sentences for a beginner. Do not change a file, and do not run anything.

4. Where are my orders? (Ask mode):
My orders are gone after I deleted the container and started a new one. Why, and what helps? Two short sentences. Do not change a file, and do not run anything.

Your turn:
Pack your own web service, and start it on a second computer.

Save dockerignore_example.txt in your project with the name .dockerignore.
Build it: docker build -t lunch .
Start it: docker run -d --name lunch --env-file .env -p 8000:8000 lunch

The finished programs are requirements.txt, dockerignore_example.txt and Dockerfile in this folder.
```

## Lecture 5: Docker Compose

```text
1. The next step (Agent mode):
Now with MySQL. Create compose.yaml with two services. db: mysql:9.7, database lunch, user lunch_user, the passwords come from .env as DB_PASSWORD and DB_ROOT_PASSWORD, a volume db_data for /var/lib/mysql, and a healthcheck with mysqladmin ping. app: build ., port 8000, SECRET_KEY from .env, DATABASE_URL with mysql+mysqlconnector, and it waits until db is healthy. Both restart unless-stopped. Short and simple for a beginner, no docstrings and no comments. Do not run it. Show the whole code in your answer.

2. Why db, and not localhost? (Ask mode):
In compose.yaml the address of the database is db and not localhost. Why? Two short sentences for a beginner. Do not change a file, and do not run anything.

3. SQLite and MySQL (Agent mode):
The app stops with AttributeError: Unsupported argument 'check_same_thread', since the database is MySQL now. Repair lunch/db.py, so that it works with SQLite and with MySQL. Short and simple for a beginner, no docstrings and no comments. Do not run it. Show the whole code in your answer.

Copilot trick, your daily five (Ask mode):
Which docker compose commands do I need every day? Start in the background with a new build, look at the log of app, see what is running, stop everything. And which one also deletes my data? Only the commands, one short comment each. Do not change a file, and do not run anything.

Your turn:
A third service: adminer, to look into your database.

docker compose reads .env, so the lines of env_example.txt must be there now. If you start the app without Docker again, it only knows SECRET_KEY and DATABASE_URL: delete the two DB lines first.
Start it: docker compose up -d --build
Look: docker compose ps
Stop it: docker compose down

The finished program is compose.yaml in this folder.
```

## Lecture 6: Tests with GitHub Actions

```text
1. test_lunch.py (Agent mode):
Create test_lunch.py for GitHub Actions, with pytest and TestClient. SECRET_KEY and DATABASE_URL are set with os.environ before the import of the app, the database is a SQLite file in the folder of the test. Three tests: health is ok, an order comes back with its id, and the report works without any order. Short and simple for a beginner, no docstrings and no comments. Do not run it. Show the whole code in your answer.

2. The workflow (Agent mode):
Create .github/workflows/tests.yml. At every push and every pull request it checks out the code, sets up Python 3.15 with the pip cache, installs requirements.txt, pytest and ruff, checks with ruff, and runs pytest. SECRET_KEY is a test value in env. Use the newest versions of the actions. Short and simple for a beginner, no docstrings and no comments. Do not run it. Show the whole code in your answer.

3. The red cross (Ask mode):
GitHub Actions is red in the step ruff check. The message is: UP017 Use datetime.UTC alias, lunch/models.py:14. What does that mean, and which command repairs it on my computer? Two short sentences for a beginner. Do not change a file, and do not run anything.

4. A real password (Ask mode):
Where do I put a real password for GitHub Actions, and how do I use it in the workflow? One short sentence and one line of YAML. Do not change a file, and do not run anything.

Your turn:
Two versions of Python at the same time: matrix.

Save workflow_tests.yml in your project as .github/workflows/tests.yml. It already has the second job from lecture 8.
Start the tests: pytest test_lunch.py

The finished programs are test_lunch.py and workflow_tests.yml in this folder.
```

## Lecture 7: Deploying to a Linux Server

```text
1. The six steps (Ask mode):
I rent an empty Ubuntu server at a provider. My project with Dockerfile and compose.yaml is on GitHub. Which steps bring my app onto it, with ssh, git clone, .env and docker compose? At most six steps, one line for each, with the command. Do not change a file, and do not run anything.

2. The lock, with Caddy (Agent mode):
Now https for my app. Add a service caddy to compose.yaml, with the ports 80 and 443, a Caddyfile and a volume for its data, and the app is no longer open on port 8000 for the world. The address is lunch.example.com. Short and simple for a beginner, no docstrings and no comments. Do not run it. Show the whole code in your answer.

3. A safer server (Ask mode):
Which five things make a new Ubuntu server safer? At most eight words each. Do not change a file, and do not run anything.

4. deploy.sh (Agent mode):
Create deploy.sh for my server: git pull, docker compose up -d --build, delete old images, and then ask /health five times with a short pause. If it never says ok, show the last 20 lines of the log of app and stop with an error. Short and simple for a beginner, no docstrings and no comments. Do not run it. Show the whole code in your answer.

Your turn:
A backup script: every night at three, keep the last seven.

On the server, compose_server.yaml takes the place of compose.yaml. Write your own address into the Caddyfile and into deploy.sh.

The finished programs are compose_server.yaml, Caddyfile and deploy.sh in this folder.
```

## Lecture 8: Deploying to Azure

```text
1. Azure or my own server? (Ask mode):
What is Azure Container Apps, compared with my own Linux server? Three short points for a beginner. Do not change a file, and do not run anything.

2. The image, after green tests (Agent mode):
Add a second job image to the workflow: it only runs on main after the tests are green, and it builds the Docker image and pushes it to ghcr.io with the GITHUB_TOKEN. Short and simple for a beginner, no docstrings and no comments. Do not run it. Show the whole code in your answer.

3. The way to Azure (Ask mode):
I want to bring my Docker image lunch to Azure Container Apps. Which az commands do I need, from az login to the finished address? Resource group lunch-rg in germanywestcentral, app lunch-club, port 8000, public, with the secret SECRET_KEY. At most five commands. Do not change a file, and do not run anything.

4. At night (Ask mode):
What does Azure Container Apps cost me, if nobody uses my app at night? Explain scale to zero in two short sentences, no prices. Do not change a file, and do not run anything.

Your turn:
Your own small app, an address for a friend, and then: delete the group.

Azure costs money. At the end: az group delete --name lunch-rg --yes

The finished program is workflow_tests.yml in this folder.
```
