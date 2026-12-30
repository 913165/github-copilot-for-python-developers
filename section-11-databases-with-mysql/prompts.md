# Databases with MySQL: Copilot prompts

Copy a prompt, and paste it into the Copilot chat. Copilot can answer a little differently each time.

## Lecture 1: Introduction

```text
1. two_clerks.py (Agent mode):
Create two_clerks.py. Two clerks, Emma and Jack, sell tickets at the same time, and both use the same file tickets.txt with the number of free tickets. Write 10 into the file. Then both read the number, Emma sells 2, Jack sells 3, and both save their own result, one after the other. Print what each one read and saved, and at the end the number in the file, and the number that would be right. Use Path from pathlib. Keep it short and simple for a beginner, no type hints, no docstrings and no comments.

2. The next step (Ask mode):
I have a small bike rental. Customers have a name and a city. Bikes have a name and a price per day. A customer rents a bike on a date for some days. Which tables do I need, and which columns? One line for each table, like name: column, column. No SQL, and no other text. Do not create a file, and do not run anything.

3. The next step (Ask mode):
In my bike rental, I put everything into one table: customer, city, bike, price, date. Emma rented 40 times, so her city Leeds is there 40 times. Now she moves to York. What is the problem? Explain it in two short sentences for a beginner. Do not create a file, and do not run anything.

4. The next step (Ask mode):
In my table customers, I have a column age. Is that a good idea? Explain it in one or two short sentences for a beginner, and tell me the better column. Do not create a file, and do not run anything.

Copilot trick, let it draw your tables (Ask mode):
Draw the three tables customers, bikes and rentals of my bike rental as simple text boxes with arrows, so that I see how they are connected. At most fifteen lines. No other text. Do not create a file, and do not run anything.

Your turn:
Three tables on paper: books, members and loans.

The finished program is two_clerks.py in this folder.
```

## Lecture 2: Installing MySQL

```text
1. The next step (Ask mode):
I install MySQL on my Windows laptop to learn it. In MySQL Configurator, there are these questions: config type (Development, Server, Dedicated), port 3306, open the Windows Firewall port, start the server at system startup. What should I choose, and why? A small table with the question, my choice, and the reason in at most six words. No other text. Do not create a file, and do not run anything.

2. setup.sql (Agent mode):
Create setup.sql for MySQL. It creates the database bike_rental, a user bike_user on localhost with the password ride-2026, and gives this user all rights on this database, but on nothing else. One short comment for each step.

3. The next step (Ask mode):
On Windows, I type mysql -u root -p in PowerShell, and I get: The term 'mysql' is not recognized as a name of a cmdlet, function, script file, or executable program. But MySQL is installed in C:\Program Files\MySQL\MySQL Server 9.7. Why? Explain it in one or two short sentences for a beginner, and show me the command that works right now. Do not create a file, and do not run anything.

4. The next step (Ask mode):
I start the mysql client on Windows, and I get: ERROR 2003 (HY000): Can't connect to MySQL server on 'localhost:3306' (10061). Yesterday it worked. Why? Explain it in one or two short sentences for a beginner, and tell me the first thing to check. Do not create a file, and do not run anything.

Your turn:
Run setup.sql, and look for bike_rental in your list.

Start the MySQL client as root and run: source setup.sql. Choose your own password in setup.sql.

The finished program is setup.sql in this folder.
```

## Lecture 3: Connecting from Python

```text
1. db.py (Agent mode):
Create db.py. The function connect returns a connection to the MySQL database bike_rental on localhost with mysql.connector. The user and the password come from a file .env with DB_USER and DB_PASSWORD, read with load_dotenv from dotenv. Keep it short and simple for a beginner, no type hints, no docstrings and no comments.

2. hello_db.py (Agent mode):
Create hello_db.py. It uses connect from db.py, asks the database for its version with SELECT VERSION(), prints it like MySQL version 9.7.2, and closes the connection. Keep it short and simple for a beginner, no type hints, no docstrings and no comments.

3. The next step (Ask mode):
My Python program stops with mysql.connector.errors.ProgrammingError: 1045 (28000): Access denied for user 'bike_user'@'localhost' (using password: YES). What does it mean, and what should I check first? One or two short sentences for a beginner. Do not create a file, and do not run anything.

4. The next step (Ask mode):
My Python program stops with mysql.connector.errors.ProgrammingError: 1044 (42000): Access denied for user 'bike_user'@'localhost' to database 'bike_rentals'. The password is right. What does it mean? One or two short sentences for a beginner. Do not create a file, and do not run anything.

Copilot trick, a small doctor for your connection (Agent mode):
Create check_db.py. It tries to connect with connect from db.py. If it works, it prints Everything is fine. If not, it prints one clear sentence for a beginner, for these three errors: wrong user or password (1045), no rights for this database or a wrong name (1044), and the server is not running (2003). Every other error prints its number and message. Keep it short and simple for a beginner, no type hints, no docstrings and no comments.

Your turn:
Ask the database for the date and the time: SELECT NOW().

Install the libraries first: pip install mysql-connector-python python-dotenv. Copy env_example.txt to .env and write your own password into it. The file .env never goes to GitHub.

The finished programs are db.py, env_example.txt, hello_db.py and check_db.py in this folder.
```

## Lecture 4: Adding and Reading Records

```text
1. create_bikes.py (Agent mode):
Create create_bikes.py. It uses connect from db.py, and creates the table bikes, if it is not there: id is the primary key and counts up by itself, name is a text with at most 50 letters and can not be empty, price is a decimal number with 2 digits after the point, and free is true at the beginning. Print a short line when it is done. Close the cursor and the connection. Keep it short and simple for a beginner, no type hints, no docstrings and no comments.

2. add_bikes.py (Agent mode):
Create add_bikes.py. It uses connect from db.py, and adds these bikes to the table bikes with executemany: City Star 12.50, Mountain Fox 18.00, Little Racer 9.90. It prints how many bikes it added. Close the cursor and the connection. Keep it short and simple for a beginner, no type hints, no docstrings and no comments.

3. show_bikes.py (Agent mode):
Create show_bikes.py. It uses connect from db.py, and prints every free bike, sorted by the price, like City Star: 12.50 per day. Use a dictionary cursor. Close the cursor and the connection. Keep it short and simple for a beginner, no type hints, no docstrings and no comments.

4. The next step (Ask mode). First type add_one.py yourself:
from db import connect

connection = connect()
cursor = connection.cursor()
cursor.execute("INSERT INTO bikes (name, price) VALUES ('Night Rider', 22.00)")
print("Added.")
cursor.close()
connection.close()

Then ask:
My program adds a bike with cursor.execute("INSERT INTO bikes ..."), and there is no error. But when I look into the table, the bike is not there. The next lines are cursor.close() and connection.close(). Why? Explain it in one or two short sentences for a beginner, and show me the corrected line. Do not create a file, and do not run anything.

5. The next step (Ask mode). First type find_bike.py yourself:
from db import connect

connection = connect()
cursor = connection.cursor()
cursor.execute("SELECT * FROM bikes WHERE name = %s", ("City Star"))
print(cursor.fetchone())
connection.close()

Then ask:
I write cursor.execute("SELECT * FROM bikes WHERE name = %s", ("City Star")), and I get ProgrammingError: Could not process parameters: str(City Star), it must be of type list, tuple or dict. Why? Explain it in one or two short sentences for a beginner, and show me the corrected line. Do not create a file, and do not run anything.

Copilot trick, realistic test data (Ask mode):
Here is my table:
CREATE TABLE customers (id INT AUTO_INCREMENT PRIMARY KEY, name VARCHAR(50) NOT NULL, city VARCHAR(50));
Write one INSERT with 6 realistic customers for testing. One has no city, one has an apostrophe in the name, and one has a very long name with 50 letters. Only the SQL. Do not create a file, and do not run anything.

Your turn:
Ask for the name and the price of a new bike, and save it.

Needs MySQL, the database bike_rental and your own .env file with DB_USER and DB_PASSWORD (see env_example.txt).

The finished programs are create_bikes.py, add_bikes.py, show_bikes.py, add_one.py, find_bike.py and customers.sql in this folder.
```

## Lecture 5: Changing and Deleting

```text
1. change_price.py (Agent mode):
Create change_price.py. It uses connect from db.py. The function change_price takes the name of a bike and a new price, changes it in the table bikes, and returns how many rows were changed. Call it for City Star with 13.90, and for Moon Bike with 5.00, and print a clear line for both, for example when no bike was found. Keep it short and simple for a beginner, no type hints, no docstrings and no comments.

2. delete_bike.py (Agent mode):
Create delete_bike.py. It uses connect from db.py. It asks Which bike should go? with input, shows the bike with its price, asks Really delete it? yes or no, and deletes it only after yes. If there is no bike with this name, it says so. Keep it short and simple for a beginner, no type hints, no docstrings and no comments.

3. The next step (Ask mode). First type big_eraser.py yourself:
from db import connect

connection = connect()
cursor = connection.cursor()
cursor.execute("UPDATE bikes SET price = 9.99")
print("Changed:", cursor.rowcount)
connection.commit()

cursor.execute("SELECT name, price FROM bikes")
for bike in cursor:
    print(bike[0], bike[1])
connection.close()

Then ask:
I wrote UPDATE bikes SET price = 9.99, and forgot the WHERE. Now every bike costs 9.99. Why? Explain it in one or two short sentences for a beginner, show me the correct line for the bike Night Rider, and tell me how I could have noticed it before the commit. Do not create a file, and do not run anything.

4. The next step (Ask mode). First type delete_star.py yourself:
from db import connect

connection = connect()
cursor = connection.cursor()
cursor.execute("DELETE FROM bikes WHERE id = 1")
connection.commit()
connection.close()

Then ask:
I delete a bike with DELETE FROM bikes WHERE id = 1, and I get IntegrityError: 1451 (23000): Cannot delete or update a parent row: a foreign key constraint fails. Why? Explain it in one or two short sentences for a beginner, and tell me what shops usually do instead of deleting. Do not create a file, and do not run anything.

Copilot trick, the look first trick (Ask mode):
I want to run this on my table. First write the SELECT with the same WHERE, so that I can see which rows will be changed. Only the SELECT, and one short warning if something in the WHERE looks dangerous.
UPDATE bikes SET free = TRUE WHERE price < 15 OR free = FALSE; Do not create a file, and do not run anything.

Your turn:
Bikes under 15 get one euro more: first the SELECT.

Needs MySQL, the database bike_rental and your own .env file with DB_USER and DB_PASSWORD (see env_example.txt).

The finished programs are change_price.py, delete_bike.py and big_eraser.py in this folder.
```

## Lecture 6: Safe Queries

```text
1. find_customer.py (Agent mode):
Create find_customer.py. It uses connect from db.py, asks Your name: with input, and prints the name and the city of every customer with this name. Put the name directly into the SQL with an f-string. This is for a lesson, I want to see why it is dangerous. Keep it short and simple for a beginner, no type hints, no docstrings and no comments.

2. find_customer.py (Agent mode):
Now make find_customer.py safe with a parameter. Change only the query and the execute line.

3. The next step (Ask mode). First type search.py yourself:
from db import connect

connection = connect()
cursor = connection.cursor()
name = "Emma"
cursor.execute("SELECT * FROM customers WHERE name = '%s'", (name,))
print(cursor.fetchall())
connection.close()

Then ask:
My safe query is cursor.execute("SELECT * FROM customers WHERE name = '%s'", (name,)), and I get a syntax error near 'Emma'''. Why? One or two short sentences for a beginner, and the corrected line. Do not create a file, and do not run anything.

4. The next step (Ask mode). First type sort_bikes.py yourself:
from db import connect

connection = connect()
cursor = connection.cursor()
column = "price"
cursor.execute("SELECT name, price FROM bikes ORDER BY %s", (column,))
for bike in cursor:
    print(bike[0], bike[1])
connection.close()

Then ask:
I want to let the user choose the column for sorting: cursor.execute("SELECT * FROM bikes ORDER BY %s", (column,)). There is no error, but the bikes are not sorted. Why? Explain it in one or two short sentences for a beginner, and show me a safe way with a small list of allowed columns. Do not create a file, and do not run anything.

Copilot trick, let it search for open doors (Ask mode):
Look at these lines, and tell me which ones are open for SQL injection. Only the line numbers, and a reason in at most eight words for each one.
1 cursor.execute("SELECT * FROM bikes WHERE free = TRUE")
2 cursor.execute(f"SELECT * FROM customers WHERE city = '{city}'")
3 cursor.execute("DELETE FROM bikes WHERE id = %s", (bike_id,))
4 cursor.execute("SELECT * FROM bikes WHERE name = '" + name + "'")
5 cursor.execute("SELECT * FROM bikes WHERE price < %s" % price) Do not create a file, and do not run anything.

Your turn:
Find all customers in one city, then try to break in.

Needs MySQL, the database bike_rental and your own .env file with DB_USER and DB_PASSWORD (see env_example.txt).

Load the tables first in the MySQL client: source sample_data.sql. For the customer O'Brien, add one row: INSERT INTO customers (name, city) VALUES ('O''Brien', 'York');

The finished programs are find_customer.py, search.py, sort_bikes.py and sample_data.sql in this folder.
```

## Lecture 7: Joins and Groups with Copilot

```text
1. show_rentals.py (Agent mode):
Here are my tables:
customers (id, name, city)
bikes (id, name, price, free)
rentals (id, customer_id, bike_id, start_date, days)
Create show_rentals.py. It uses connect from db.py, and prints every rental, sorted by the date, like 2026-12-01: Emma rented City Star for 3 days. Use a dictionary cursor and a JOIN. Keep it short and simple for a beginner, no type hints, no docstrings and no comments.

2. money_per_bike.py (Agent mode):
Create money_per_bike.py. It uses connect from db.py. For every bike, it prints how often it was rented, and how much money it made (price times days), the best bike first. Bikes without a rental are there, too, with 0. Use LEFT JOIN and GROUP BY. Keep it short and simple for a beginner, no type hints, no docstrings and no comments.

3. The next step (Ask mode). First type all_customers.py yourself:
from db import connect

connection = connect()
cursor = connection.cursor()
cursor.execute("""
    SELECT customers.name, rentals.start_date FROM customers
    JOIN rentals ON rentals.customer_id = customers.id
""")
for name, start in cursor:
    print(name, start)
connection.close()

Then ask:
My list of customers with their rentals misses Noah. He is in the table customers, but he never rented a bike. My query is SELECT customers.name, rentals.start_date FROM customers JOIN rentals ON rentals.customer_id = customers.id. Why? Explain it in one or two short sentences for a beginner, and show me the corrected line. Do not create a file, and do not run anything.

4. The next step (Ask mode). First type popular.py yourself:
from db import connect

connection = connect()
cursor = connection.cursor()
cursor.execute("""
    SELECT bike_id, COUNT(*) FROM rentals
    WHERE COUNT(*) > 1 GROUP BY bike_id
""")
print(cursor.fetchall())
connection.close()

Then ask:
I want the bikes that were rented more than once. I write SELECT bike_id, COUNT(*) FROM rentals WHERE COUNT(*) > 1 GROUP BY bike_id, and I get ERROR 1111 (HY000): Invalid use of group function. Why? Explain it in one or two short sentences for a beginner, and show me the corrected line. Do not create a file, and do not run anything.

Copilot trick, ask for questions (Ask mode):
With the same tables: which 5 questions could the boss of the bike rental ask, that need a JOIN or a GROUP BY? One short line each, no SQL. Do not create a file, and do not run anything.

Your turn:
Which bikes have never been rented? LEFT JOIN and NULL.

Needs MySQL, the database bike_rental and your own .env file with DB_USER and DB_PASSWORD (see env_example.txt).

Load the tables first in the MySQL client: source sample_data.sql

The finished programs are show_rentals.py, money_per_bike.py, all_customers.py, popular.py and sample_data.sql in this folder.
```

## Lecture 8: Stored Procedures

```text
1. rent_bike.sql (Agent mode):
Create rent_bike.sql for MySQL. The procedure rent_bike gets p_customer_id, p_bike_id and p_days. It adds a rental with today's date, and sets the bike to not free. If the bike is not free, it stops with the message This bike is not free, with SIGNAL. Drop the procedure first, if it exists. Use DELIMITER. No comments.

2. call_rent.py (Agent mode):
Create call_rent.py. It uses connect from db.py, calls the procedure rent_bike with callproc for customer 1, bike 2 and 3 days, and prints The bike is yours. If MySQL sends an error, it prints only the message of the error. Commit at the right place. Keep it short and simple for a beginner, no type hints, no docstrings and no comments.

3. The next step (Ask mode):
I call my procedure rent_bike with cursor.callproc("rent_bike", (1, 2)), and I get 1318 (42000): Incorrect number of arguments for PROCEDURE bike_rental.rent_bike; expected 3, got 2. What does it mean? One or two short sentences for a beginner, and the corrected line. Do not create a file, and do not run anything.

4. The next step (Ask mode):
I call a procedure, and get PROCEDURE bike_rental.rent_bikes does not exist. But I created it yesterday. How can I see all procedures of my database? One short sentence, and the SQL line. Do not create a file, and do not run anything.

Copilot trick, let it explain old procedures (Ask mode):
Explain this old procedure for a beginner. One short line for each step, and at the end one thing that could be better.
CREATE PROCEDURE p1(IN a INT)
BEGIN
  UPDATE bikes SET free = TRUE WHERE id = a;
  DELETE FROM rentals WHERE bike_id = a AND start_date END Do not create a file, and do not run anything.

Your turn:
A procedure that brings a bike back: free is true again.

Needs MySQL, the database bike_rental and your own .env file with DB_USER and DB_PASSWORD (see env_example.txt).

Load the procedure as root in the MySQL client: source rent_bike.sql

The finished programs are rent_bike.sql and call_rent.py in this folder.
```

## Lecture 9: Transactions

```text
1. give_credit.py (Agent mode):
Create give_credit.py. It uses connect from db.py. The table customers has a column credit. The function give_credit takes the id of the giver, the id of the receiver, and an amount. It takes the amount from the giver, and adds it to the receiver. If the giver has not enough credit, it raises ValueError. If anything goes wrong, it rolls back and raises the error again, and only at the end it commits. Call it for customer 1 to 2 with 20, and print the credit of both before and after. Keep it short and simple for a beginner, no type hints, no docstrings and no comments.

2. The next step (Ask mode). First type power_out.py yourself:
from db import connect

connection = connect()
cursor = connection.cursor()
cursor.execute("UPDATE customers SET credit = credit - 20 WHERE id = 1")
connection.commit()
print("20 taken from Emma")
raise SystemExit("The power goes out!")
cursor.execute("UPDATE customers SET credit = credit + 20 WHERE id = 2")
connection.commit()

Then ask:
My program takes 20 from Emma, commits, and then adds 20 to Jack, and commits again. Between the two, the power goes out. What happens to the 20, and what is the right place for commit? One or two short sentences for a beginner. Do not create a file, and do not run anything.

3. The next step (Ask mode):
In MySQL, my change is done, but I forgot connection.commit(). The program prints the new value correctly. But in my second program, I still see the old value. Why? Explain it in one or two short sentences for a beginner. Do not create a file, and do not run anything.

4. The next step (Ask mode):
Two people rent the last bike in the same second. Both programs read free = TRUE, and both rent it. How do I stop this with one small change in the SELECT? One or two short sentences for a beginner, and the SQL line. Do not create a file, and do not run anything.

Copilot trick, play the power cut in your head (Ask mode):
Look at my steps: 1. read the credit of Emma, 2. take 20 from Emma, 3. add 20 to Jack, 4. write a line into the table history. What can go wrong between the steps? A small table with after step, what can go wrong, and what the customer sees, in at most eight words each. Do not create a file, and do not run anything.

Your turn:
Give more credit than Emma has: do the numbers still fit?.

Needs MySQL, the database bike_rental and your own .env file with DB_USER and DB_PASSWORD (see env_example.txt).

Load the column credit in the MySQL client: source credit.sql

The finished programs are credit.sql, give_credit.py, power_out.py and show_credit.py in this folder.
```

## Lecture 10: Case Study: Repair Shop

```text
1. Step 1, the tables (Agent mode):
Step 1. Create repair_shop.sql for MySQL. Two tables in the database bike_rental: owners with id, name and phone, and repairs with id, owner_id, bike, problem, price, brought and finished. The id counts up by itself, owner_id is a foreign key, brought is a date with today as the default, price and finished are empty at the beginning. Create them only if they are not there. No comments.

2. Step 2, the functions, in the same chat (Agent mode):
Step 2. Create repair_shop.py. It uses connect from db.py. The function bring takes the connection, a name, a phone number, a bike and a problem. It uses the owner with this phone number again, or adds a new one, then adds the repair, and returns the id of the repair. The function finish takes the connection, the id of a repair and a price, and sets the price and today as finished. The function waiting takes the connection, and returns the repairs that are not finished, the oldest first, with the name of the owner. bring and finish commit at the end. No print in this file. Keep it short and simple for a beginner, no type hints, no docstrings and no comments.

3. Step 3, a day in the shop, in the same chat (Agent mode):
Step 3. Create shop_day.py. It uses repair_shop.py and connect from db.py. Olivia with the phone number 555-0101 brings a City Star with a flat tire, Jack with 555-0102 brings a Mountain Fox with broken brakes, and Olivia brings a second bike, a Little Racer with a loose chain. Then the first repair is finished for 15.00. At the end, print all waiting repairs, one clear line for each one. Keep it short and simple for a beginner, no type hints, no docstrings and no comments.

Without Copilot. Type show_owners.py yourself, and run it:
from db import connect

connection = connect()
cursor = connection.cursor()
cursor.execute("SELECT id, name, phone FROM owners")
for owner in cursor:
    print(owner)
connection.close()

4. The next step (Ask mode). First type monday.py yourself:
from db import connect
from repair_shop import bring

connection = connect()
bring(connection, "Olivia", "555 0101", "City Star", "loose bell")

cursor = connection.cursor()
cursor.execute("SELECT id, name, phone FROM owners")
for owner in cursor:
    print(owner)
connection.close()

Then ask:
In my repair shop, Olivia is in the table owners two times, because once she gave her number as 555-0101, and once as 555 0101. How can I stop this? One or two short sentences for a beginner, and the smallest change in Python. Do not create a file, and do not run anything.

Copilot trick, think one month ahead (Ask mode):
Look at my repair shop with the tables owners and repairs. What will the owner of the shop want next month? Three small ideas, one line each, and for each one the new column or table that I would need. No code. Do not create a file, and do not run anything.

Your turn:
A column paid, and all finished repairs that are not paid.

Needs MySQL, the database bike_rental and your own .env file with DB_USER and DB_PASSWORD (see env_example.txt).

Load the two tables in the MySQL client: source repair_shop.sql

The finished programs are repair_shop.sql, repair_shop.py, shop_day.py, show_owners.py and monday.py in this folder.
```
