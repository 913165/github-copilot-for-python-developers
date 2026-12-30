# Copilot for Bigger Projects: Copilot prompts

Copy a prompt, and paste it into the Copilot chat. Copilot can answer a little differently each time.

## Lecture 1: Introduction

```text
1. Why big projects are harder (Ask mode):
Why do the answers of an AI assistant get worse, when a Python project gets bigger? Three short points. Do not change a file, and do not run anything.

2. The four tools (Ask mode):
What are these four for in GitHub Copilot: project rules, prompt files, custom agents, MCP servers? One short sentence for each, with the example of a new colleague in an office. Do not change a file, and do not run anything.

3. Without rules, and with rules (Agent mode):
Write a function for my FastAPI lunch app, that counts the orders of one dish. The orders are a list of dictionaries with name and dish.

4. Without rules, and with rules (Agent mode):
Write a function for my FastAPI lunch app, that counts the orders of one dish. The orders are a list of dictionaries with name and dish.

Your turn:
Which sentence do you write again and again? That’s your first rule.

Copy env_example.txt to a file with the name .env. Here, only the line SECRET_KEY is needed.
Install it first: pip install -r requirements.txt pytest
Start the tests: python -m pytest

The finished programs are lunch/__init__.py, lunch/settings.py, lunch/db.py, lunch/log.py, lunch/models.py, lunch/stats.py, test_stats.py, requirements.txt and env_example.txt in this folder.
```

## Lecture 2: Project Rules for Copilot

```text
1. The rules of the project (Agent mode):
Write .github/copilot-instructions.md for my lunch club app. What it is: FastAPI, Python 3.15, SQLModel, MySQL, tests with pytest. Rules: type hints everywhere, English names, no print but the logger lunch, every new function gets a test in test_lunch.py, never write a secret into the code. And how to check: ruff check . and pytest. At most 15 lines of Markdown.

2. Good rules, bad rules (Ask mode):
These are rules in my copilot-instructions.md: 1. Write good code. 2. Be careful. 3. Make it fast. 4. Use type hints. 5. Always use modern best practices. Which ones help you, and which ones do not? Three short sentences. Do not change a file, and do not run anything.

3. Rules only for tests (Agent mode):
Write .github/instructions/tests.instructions.md for my Python project: only for files with the name test_*.py, with applyTo in the head. The rules: pytest, one check per test, the name of the test says what is checked, no real database but SQLite, no sleep. At most 10 lines.

4. Look into the references (Ask mode):
What does the function report do? One short sentence. Do not change a file, and do not run anything.

Your turn:
Five rules for your project. Then ask with them, and without them.

The folder dot-github is the folder .github of the project, with a name that you can see. Copy it into your project, and call it .github

The finished programs are dot-github/copilot-instructions.md and dot-github/instructions/tests.instructions.md in this folder.
```

## Lecture 3: Reusable Prompts

```text
1. The first prompt file (Agent mode):
Write a prompt file .github/prompts/new-endpoint.prompt.md for GitHub Copilot. The head has description and agent: agent. The text: create a new endpoint in lunch/main.py for the task that I write behind the command, first read lunch/models.py, use the same style as the other endpoints, log what happens, write a test with a good and a bad request into test_lunch.py, and at the end list what changed in three lines.

2. Use it (Agent mode):
/new-endpoint GET /orders/today, all orders of today, sorted by the dish

3. Explain an error (Agent mode):
Write a second prompt file .github/prompts/explain-error.prompt.md: explain the error message in one simple sentence, show the line where it begins, say the cause, and suggest the smallest repair, but do not change a file.

Your turn:
Save the prompt, that you write most often. Use it three times.

The folder dot-github is the folder .github of the project, with a name that you can see. Copy it into your project, and call it .github

In the chat, type / and then the name: /new-endpoint

The finished programs are dot-github/prompts/new-endpoint.prompt.md and dot-github/prompts/explain-error.prompt.md in this folder.
```

## Lecture 4: Custom Agents

```text
1. The reviewer (Agent mode):
Write a custom agent for GitHub Copilot, .github/agents/reviewer.agent.md. The head: name Reviewer, a description that says when to use it, and tools: only read and search, so it can never change a file. The text: you are a strict but friendly reviewer for a FastAPI project; look for wrong results, missing error handling, security and missing tests; do not talk about style, ruff does that; answer with at most five points, the most important first, each with file, line and a small repair.

2. Ask the reviewer (choose Reviewer) (Agent mode):
Look at the new endpoint DELETE /orders/{order_id} in lunch/main.py.

3. The repair (Agent mode):
Repair the endpoint DELETE /orders/{order_id} in lunch/main.py: 404 if the order does not exist, status code 204 and no body, and the logger instead of print. Short and simple for a beginner, no docstrings and no comments. Do not run it. Show the whole code in your answer.

Your turn:
Build the teacher, that only gives hints. Does it stay strong?

The folder dot-github is the folder .github of the project, with a name that you can see. Copy it into your project, and call it .github

lunch/main.py is the finished version, with the repaired endpoint. In it, timezone.utc is already UTC, because ruff asks for that.

The finished programs are dot-github/agents/reviewer.agent.md and lunch/main.py in this folder.
```

## Lecture 5: Connecting Tools with MCP

```text
1. What is MCP? (Ask mode):
What is MCP, the Model Context Protocol? Explain it with a USB socket, in two short sentences for a beginner. Do not change a file, and do not run anything.

2. Your own server (Agent mode):
Write lunch_mcp.py, a small MCP server with the official Python SDK version 2, so with: from mcp.server import MCPServer. The name of the server is lunch. It reads the SQLite file lunch.db with sqlite3, only for reading. The table lunchorder has the columns id, name, dish, created. Two tools: orders_of_day(day) returns all orders of a day like 2026-12-30, and count_dish(dish) returns how often a dish was ordered. Every tool needs a one-line docstring, because Copilot reads it. At the end mcp.run() under the main guard.

3. The brackets (Agent mode):
My MCP server lunch_mcp.py stops at the start with: TypeError: The @tool decorator was used incorrectly. Did you forget to call it? Use @tool() instead of @tool. Repair it.

4. Ask your database (Agent mode):
What do I have to cook today, and for whom?

5. The wrong folder (Agent mode):
Error executing tool orders_of_day, unable to open database file. lunch.db is in the same folder as lunch_mcp.py, but PyCharm starts the server from another folder. Repair only the function connect_database, with Path(__file__).

6. Ask your database (Agent mode):
What do I have to cook today, and for whom?

7. A server from a stranger (Ask mode):
I found an MCP server from an unknown person on the internet. Which three things do I check before I connect it with Copilot? One short sentence for each. Do not change a file, and do not run anything.

Your turn:
A third tool: the favorite dish of a person.

Install it first: pip install mcp
Then start make_lunch_db.py one time. It makes lunch.db with five orders.
Write the paths of your own computer into mcp_example.json, and use it as mcp.json in the Copilot settings.

The finished programs are lunch_mcp.py, make_lunch_db.py and mcp_example.json in this folder.
```

## Lecture 6: Reviewing Pull Requests

```text
1. The text of the pull request (Ask mode):
Write the text of a pull request for my change: the lunch app can now delete an order with DELETE /orders/{order_id}. 404 if it does not exist, 204 if it worked, two new tests. A title and three parts: What, Why, How to test. At most ten lines of Markdown. Do not change a file, and do not run anything.

2. Two tests (Agent mode):
Write two tests with pytest and the TestClient client for DELETE /orders/{order_id}: deleting an order gives 204 and the order is gone from GET /orders, and deleting the order 999 gives 404. A new order is made with POST /orders and the json name Emma and dish Tomato soup. Short and simple for a beginner, no docstrings and no comments. Do not run it. Show the whole code in your answer.

3. Can it ever fail? (Agent mode):
Look at the line with is not in my test test_delete_order_returns_204_and_removes_order. Can this test ever fail? Say why in one short sentence, and give me a better line.

4. Who may delete? (Ask mode):
Our lunch app has no login yet, but everybody can delete the order of everybody. What do you suggest for now, and what later? Two short sentences. Do not change a file, and do not run anything.

5. Copilot and people (Ask mode):
Which kinds of pull requests can you review well, and which ones does a person have to look at? Two short sentences. Do not change a file, and do not run anything.

Your turn:
A small branch, a pull request, and let Copilot read it.

Start the tests: python -m pytest

The finished program is test_lunch.py in this folder.
```
