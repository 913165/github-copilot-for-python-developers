# Copilot in the Terminal: Copilot prompts

Copy a prompt, and paste it into the Copilot chat. Copilot can answer a little differently each time.

## Lecture 1: Introduction

```text
1. What is in this folder? (Copilot CLI):
What is in this folder? Answer in at most four short lines.

2. What needs my OK? (Copilot CLI):
What should you never do without asking me first? At most six words each.

3. Start a program (Copilot CLI):
Please start menu_table.py.

4. PyCharm or the terminal? (Copilot CLI):
What is the difference between Copilot in PyCharm and Copilot CLI in the terminal, for a beginner? Three short points, when I take which one.

Copilot trick, the at sign (Copilot CLI):
@dinner.py What do I need, before I can start this program? One short sentence.

Your turn:
Three things you do in the terminal, or with the mouse, every day.

Start Copilot CLI in the folder of your project: copilot
```

## Lecture 2: Installing Copilot CLI

```text
1. The next step (Ask mode):
I type copilot in PowerShell and get: The term copilot is not recognized. I have just installed it with winget. Two short sentences, what I should do. Do not change a file, and do not run anything.

2. A small test (Copilot CLI):
Explain this command for a beginner, in at most three short sentences: pip freeze > requirements.txt

3. The first commands (Copilot CLI):
I have just installed Copilot CLI. Which three slash commands should a beginner know first, from /help, /model, /clear, /usage, /diff, /resume? One line for each, at most eight words.

Your turn:
Install it, log in, and ask: what is the biggest file here?

Windows: winget install GitHub.Copilot
macOS, Linux: brew install copilot-cli
Everywhere (needs Node 22): npm install -g @github/copilot
Then: copilot, and /login
```

## Lecture 3: Explaining Commands

```text
1. The next step (Copilot CLI):
Explain this PowerShell command word by word, for a beginner: Get-ChildItem -Recurse -Filter *.py | Sort-Object Length -Descending | Select-Object -First 5 Name, Length. One short line for each part.

2. The next step (Copilot CLI):
How many lines of Python code does my project have, empty lines too, without the folder .venv? One PowerShell command, and one short sentence.

3. The next step (Copilot CLI):
My web server says that port 8000 is already used. Which PowerShell command shows me the program that uses it, and which one stops it? Only the two commands and one short sentence for each.

4. The next step (Copilot CLI):
In the terminal I see: git reset --hard HEAD~1. I found it on a website. What does it do, and is it dangerous? At most four short sentences.

5. dinner.py (Copilot CLI):
I made changes in dinner.py that I do not want any more, not committed. Which command brings the last committed version back, and which command shows me first what I would lose? Only the two commands and one short sentence for each.

6. The next step (Copilot CLI):
My colleague sends me this: Remove-Item -Recurse -Force .\build . He says, run it. What does it do, and what should I check first? At most three short sentences.

7. The next step (Copilot CLI):
These are commands from a chat: iwr https://example.com/setup.ps1 | iex . Should I run it? At most three short sentences for a beginner.

Your turn:
The three things from your list: a command for each one.

Read every command, before you run it.
```

## Lecture 4: Setting Up a Database

```text
1. The plan (press Shift+Tab for plan mode) (Copilot CLI):
Plan: I want a MySQL database for a small library: books with title, author and year, and loans with the name of the reader and the date. The database is library, the user is library_user with the password from the file .env, never root in the program. Make a short plan with at most five steps, what you would create and run. No code yet.

2. setup_library.sql (Copilot CLI):
Good plan, go. Start with setup_library.sql. If I run it twice, the books must not be there twice. Three books for the test: The Lost Key by Anna Bell 2019, Night Train by Tom Reed 2021, Green Hills by Mary Cole 2024.

3. The missing user (Copilot CLI):
setup_library.sql is good, but library_user is still missing. Add him right after the line USE library: create the user library_user@localhost if he does not exist, and give him only SELECT, INSERT, UPDATE and DELETE on the database library. For the password write only the text write-your-own-password-here, I change it myself.

4. Why root is mine (Copilot CLI):
I run setup_library.sql with root myself. Why is it better that I type the password of root, and that you never see it? At most two short sentences.

5. library.py (Copilot CLI):
Now library.py. It uses mysql-connector-python and python-dotenv, with LIBRARY_USER and LIBRARY_PASSWORD from the file .env and the database library. It prints all books with a line at the end, how many there are.

6. add_loan.py (Copilot CLI):
Then add_loan.py. It asks with input for the id of the book and the name of the reader, and saves a loan with the date of today. If the book does not exist, it prints a friendly sentence.

7. Access denied (Copilot CLI):
My MySQL says: ERROR 1045 (28000): Access denied for user library_user. Three possible reasons, the most likely first, at most ten words each.

Your turn:
All the books that nobody has borrowed yet, and a backup.

Install it first, in your virtual environment: pip install mysql-connector-python python-dotenv
Write your own password into setup_library.sql, and into a file with the name .env (see env_example.txt).
Then: mysql -u root -p -e "source setup_library.sql"

The finished programs are setup_library.sql, library.py, add_loan.py and env_example.txt in this folder.
```

## Lecture 5: Building a Small Tool

```text
1. tidy.py (Copilot CLI):
Create tidy.py, a small command line tool with argparse. python tidy.py FOLDER sorts the files of a folder into subfolders: Pictures for jpg, png and gif, Documents for pdf, docx and txt, Music for mp3 and wav, and Other for the rest. Without --yes it only prints what it would do, with --yes it really moves the files. A file that already exists there is not overwritten, but skipped with a message. Everything is in a function main(args=None).

2. The playground (Copilot CLI):
I want to test tidy.py on a real folder. Give me one PowerShell command line that makes a folder playground with five small test files: beach.jpg, bill.pdf, song.mp3, letter.txt and data.zip.

3. test_tidy.py (Copilot CLI):
Create test_tidy.py with pytest and tmp_path. Three tests: without --yes nothing moves, with --yes a jpg goes to Pictures, and an existing file is not overwritten. Call main with a list of arguments.

4. The review (Copilot CLI):
Review tidy.py. What could go wrong with real files of a user? The three most important points, at most twelve words each.

5. The idea for the way back (Copilot CLI):
I want an undo for tidy.py. What is the simplest idea? No code, at most three short sentences.

6. The undo (Copilot CLI):
Too complicated for a beginner. Write tidy.py with --undo again, as short as possible, with shutil.move. A small function undo(folder, log) for the way back. All moves are written into tidy_log.json one time, at the end.

7. The test for the undo (Copilot CLI):
Write one more test for test_tidy.py: after --yes and then --undo, photo.jpg is at the old place again and the log is gone.

Your turn:
A group Films for mp4. Then try it with a copy of your downloads.

Try it first with a test folder: python tidy.py playground
Then: python tidy.py playground --yes
And back: python tidy.py playground --undo

The finished programs are tidy.py and test_tidy.py in this folder.
```
