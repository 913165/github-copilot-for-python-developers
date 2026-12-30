# Testing with pytest: Copilot prompts

Copy a prompt, and paste it into the Copilot chat. Copilot can answer a little differently each time.

## Lecture 1: Introduction

```text
1. ticket.py (Ask mode). First type by_hand.py yourself:
from ticket import ticket_price

print(ticket_price(3))
print(ticket_price(15))
print(ticket_price(30))

Then ask:
I test ticket.py by hand, with print, after every change. Why is a test file better? Two short sentences. Do not create a file, and do not run anything.

2. test_ticket.py (Agent mode):
Create test_ticket.py for ticket.py with pytest: three test functions, one for a small child, one for a teenager, one for an adult. Clear names. Short and simple for a beginner, no type hints, no docstrings and no comments.

Copilot trick, where do I start? (Ask mode):
My program has 12 functions and not one test. Where do I start? Three short points. Do not create a file, and do not run anything.

Your turn:
Break the function on purpose, and read the red text.

Install pytest first: pip install pytest
Then write pytest in the terminal.

The finished programs are ticket.py, by_hand.py and test_ticket.py in this folder.
```

## Lecture 2: Your First Test

```text
1. The next step (Ask mode). First type test_seats.py yourself:
from seats import free_seats


def test_free_seats():
    all_seats = 100
    sold = 30
    result = free_seats(all_seats, sold)
    assert result == 70

Then ask:
My test says: assert 5 == 12, where 5 = ticket_price(17). What do the two numbers mean, and which one is wrong? Two short sentences. Do not create a file, and do not run anything.

2. ticket_check.py (Ask mode):
I run pytest, and it says no tests ran. My file has the name ticket_check.py, and my function is called check_child. Why? One or two short sentences, and the two right names. Do not create a file, and do not run anything.

Copilot trick, ask for the borders (Ask mode):
Which ages should I test for ticket_price, so that I find mistakes at the borders? Only the ages, and the expected price for each one, as a small table. Do not create a file, and do not run anything.

Your turn:
Is a number even? Three tests, and do not forget the zero.

The finished programs are seats.py, test_seats.py and test_child.py in this folder.
```

## Lecture 3: Testing Errors

```text
1. test_bank_box.py (Agent mode):
Create test_bank_box.py. One test puts two coins in and checks the total. One test checks that put(-1) raises a ValueError, and that the message has the word bigger in it. Use pytest.raises with match. Short and simple for a beginner, no type hints, no docstrings and no comments.

2. The next step (Ask mode). First type test_minus.py yourself:
import pytest

from bank_box import BankBox


def test_minus():
    box = BankBox()
    box.put(-1)
    with pytest.raises(ValueError):
        pass

Then ask:
My test is: def test_minus(): box = BankBox(); box.put(-1); with pytest.raises(ValueError): pass. It fails with ValueError. Why? One or two short sentences, and the correct lines. Do not create a file, and do not run anything.

Copilot trick, let it play the mean user (Ask mode):
Which three values could a user put into BankBox, that I did not think of? A small table with the value and what happens. Do not create a file, and do not run anything.

Your turn:
An age: errors for -1 and for 200, and a test for both.

The finished programs are bank_box.py, test_bank_box.py and test_minus.py in this folder.
```

## Lecture 4: Fixtures

```text
1. test_box_fixture.py (Agent mode):
In five tests, I write box = BankBox(), box.put(5), box.put(10). Create test_box_fixture.py with a fixture filled_box, and three tests that use it: the total, the number of coins, and one more coin. Short and simple for a beginner, no type hints, no docstrings and no comments.

2. The next step (Ask mode):
What is the difference between a normal function that returns a box, and a fixture? Two short sentences. Do not create a file, and do not run anything.

3. The next step (Ask mode). First type test_more_coins.py yourself:
def test_three_more(filled_box):
    for coin in [1, 1, 1]:
        filled_box.put(coin)
    assert filled_box.total() == 18

Then ask:
My test uses filled_box, and I get: fixture 'filled_box' not found. The fixture is in another test file. Why? One or two short sentences, and where it belongs. Do not create a file, and do not run anything.

Copilot trick, write the test first (Agent mode):
Here is my test, but the function is not there yet. Write tip.py with the function, so that the test is green.
from tip import tip_for

def test_tip():
    assert tip_for(20, 10) == 2
    assert tip_for(50, 20) == 10

Your turn:
A shopping list with three things, and two tests.

The finished programs are conftest.py, test_box_fixture.py, test_more_coins.py, test_note.py, test_tip.py and tip.py in this folder.
```

## Lecture 5: One Test, Many Values

```text
1. test_ticket_many.py (Agent mode):
Create test_ticket_many.py for ticket.py. One test function with pytest.mark.parametrize, for the ages 0, 5, 6, 17, 18 and 90 with the prices 0, 0, 5, 5, 12 and 12. Short and simple for a beginner, no type hints, no docstrings and no comments.

2. The next step (Ask mode):
My parametrize says: in "parametrize" the number of names (2): ['age', 'price'] must be equal to the number of values (1): (5,). What is wrong? One or two short sentences for a beginner. Do not create a file, and do not run anything.

Copilot trick, give the values a name (Ask mode):
pytest -v shows test_ticket_price[0-0], test_ticket_price[5-0]. I want names like baby, last free year, first paid year. Show me the smallest change for: @pytest.mark.parametrize("age, price", [(0, 0), (5, 0), (6, 5)]). Do not create a file, and do not run anything.

Your turn:
A password with at least 8 letters: test 7, 8 and 9.

The finished program is test_ticket_many.py in this folder.
```

## Lecture 6: Test Data from a File

```text
Copilot trick, let it write the data, too (Agent mode):
Write ticket_cases.csv with 8 rows for ticket_price, with the borders, and nothing that is there two times. Only the csv.

1. test_ticket_file.py (Agent mode):
Create test_ticket_file.py. It reads the file ticket_cases.csv with the columns age and price, and uses every row as one test with parametrize. The file is in the same folder as the test. Short and simple for a beginner, no type hints, no docstrings and no comments.

2. The next step (Ask mode):
I read test cases from a csv file, and my test fails with assert 0 == '0'. Why? One or two short sentences for a beginner, and the corrected line. Do not create a file, and do not run anything.

Your turn:
Two ages of your own in Excel, then a wrong price.

The new rule is your exercise: people older than 65 pay 5. Add the line 66,5 to ticket_cases.csv, change the line with 90, and add the rule to ticket.py.

The finished programs are ticket_cases.csv and test_ticket_file.py in this folder.
```

## Lecture 7: Replacing Parts with Mocks

```text
1. test_weather.py (Agent mode):
Create test_weather.py. It tests clothes for a cold day and a warm day, without the internet: replace weather.temperature with monkeypatch and a lambda. Short and simple for a beginner, no type hints, no docstrings and no comments.

2. The next step (Ask mode). First type test_cold.py yourself:
import weather


def test_cold(monkeypatch):
    monkeypatch.setattr("requests.temperature", lambda city: 5)
    assert weather.clothes("Paris") == "Take a coat"

Then ask:
My test uses monkeypatch.setattr("requests.temperature", ...), and I get an AttributeError. Which name do I have to replace? One or two short sentences for a beginner. Do not create a file, and do not run anything.

3. The next step (Ask mode). First type test_fake.py yourself:
import weather


def test_clothes(monkeypatch):
    monkeypatch.setattr(weather, "temperature", lambda city: 5)
    monkeypatch.setattr(weather, "clothes", lambda city: "Take a coat")
    assert weather.clothes("Paris") == "Take a coat"

Then ask:
My colleague replaces everything with fakes, even the function that is tested. What is the problem? One or two short sentences for a beginner. Do not create a file, and do not run anything.

Copilot trick, test the bad day (Agent mode):
Write one test for weather.py: the internet is down, so requests.get raises requests.ConnectionError. The function clothes must not hide the error. Use monkeypatch. Short and simple for a beginner, no type hints, no docstrings and no comments.

Your turn:
Exactly ten degrees: what do you expect?.

Install the library first: pip install requests. The address in weather.py is only an example.

The finished programs are weather.py, test_weather.py and test_offline.py in this folder.
```

## Lecture 8: Finding Missing Tests

```text
1. ticket.py (Ask mode):
pytest-cov says: ticket.py 6 statements, 1 missed, 83%, missing line 5. The tests check only 3 and 40. Which test is missing? One short sentence, and the test. Do not create a file, and do not run anything.

2. The next step (Ask mode):
I have 100 percent coverage. Does it mean that my program has no mistakes? Two short sentences. Do not create a file, and do not run anything.

Copilot trick, test your tests (Ask mode):
I want to know if my tests are good. Give me three small mistakes that I can put into ticket.py by hand, one after the other, to see if my tests find them. One line each. Do not create a file, and do not run anything.

Your turn:
Which line is missing? And all three mistakes.

Install the tool first: pip install pytest-cov
Then: pytest --cov=ticket --cov-report=term-missing test_borders.py

The finished programs are test_borders.py and test_nothing.py in this folder.
```

## Lecture 9: Case Study: Shop Tests

```text
1. test_shop.py (Agent mode):
The rule for the code SAVE10 is: 10 percent off, from 50 euros on. Create test_shop.py for shop.py with pytest: an empty cart, two products, a wrong count, and the code SAVE10 with 49.99, 50 and 60. Use a fixture cart. No comments.

2. The next step (Ask mode):
My test for exactly 50 euros fails: assert 50 == 45.0. Is the test wrong or the code? One or two short sentences, and the corrected line. Do not create a file, and do not run anything.

Copilot trick, what did I forget? (Ask mode):
Before I give my shop to a customer: which three tests are still missing for Cart? One short line each, no code. Do not create a file, and do not run anything.

Your turn:
The three missing tests that Copilot named.

The finished programs are shop.py and test_shop.py in this folder.
```
