# Diagrams with Copilot: Copilot prompts

Copy a prompt, and paste it into the Copilot chat. Copilot can answer a little differently each time.

## Lecture 1: Introduction

```text
1. vending.mmd (Agent mode):
Create vending.mmd. Draw a Mermaid flowchart for a vending machine: insert a coin, choose a drink, is it enough money, if not ask for more coins, if yes give the drink and the change. Only the Mermaid code.

2. The next step (Ask mode). First type pay.mmd yourself:
flowchart TD
    A[Pay (cash)] --> B[Done]

Then ask:
My Mermaid line is A[Pay (cash)] --> B, and I get a parse error. Why? One short sentence, and the corrected line. Do not create a file, and do not run anything.

3. The next step (Ask mode). First type coffee.mmd yourself:
flowchart TD
    A[Insert a coin] --> C[Give the drink]
    C --> end

Then ask:
My Mermaid flowchart has the line C --> end, and the diagram breaks. Why? One short sentence, and the corrected line. Do not create a file, and do not run anything.

Copilot trick, the text of the picture (Ask mode):
What is better for the documentation of my project: a screenshot of a diagram, or Mermaid text in the README? Two short sentences. Do not create a file, and do not run anything.

Your turn:
Your morning, with one question: is it raining?

Open the .mmd file in PyCharm, and click on Preview.

The finished program is vending.mmd in this folder.
```

## Lecture 2: Use Case and Class Diagrams

```text
1. library_use.mmd (Agent mode):
Create library_use.mmd. Draw a use case diagram for a small library with Mermaid as a flowchart: the member can search a book, borrow a book and give it back, the librarian can add a book and remove a book. Persons are round, and the things they do are in boxes with round ends. Only the Mermaid code.

2. library_classes.mmd (Agent mode):
Create library_classes.mmd. Draw a Mermaid class diagram for library.py. Only the Mermaid code.

3. The next step (Ask mode):
In class diagrams, I see three kinds of lines: a simple arrow, a line with an empty triangle, and a line with a filled diamond. A small table with the line in Mermaid, its name, and an example from a library. Do not create a file, and do not run anything.

Copilot trick, compare it with the code (Ask mode):
My class diagram says that Book has title, author and lent_to, and Member has borrow. My code has now: class Book with title, author, lent_to and pages, and class Member with name, books, borrow and give_back. What is missing in the diagram? One line for each class. Do not create a file, and do not run anything.

Your turn:
A gym: a member, a trainer, somebody at the desk.

The finished programs are library.py, library_use.mmd, library_classes.mmd and new_classes.mmd in this folder.
```

## Lecture 3: Sequence Diagrams

```text
1. pizza.mmd (Agent mode):
Create pizza.mmd. Draw a Mermaid sequence diagram for ordering a pizza online: the customer sends the order to the website, the website asks the bank for the payment, the bank says yes, the website sends the order to the kitchen, and the customer gets a message with the time. Only the Mermaid code.

2. pizza.mmd (Agent mode):
Add the case that the bank says no, with alt and else. Change only pizza.mmd.

3. The next step (Ask mode). First type order.mmd yourself:
sequenceDiagram
    actor Customer
    participant Website
    participant Bank
    Customer->>Website: Place order
    Website->>Bank Request payment

Then ask:
My sequence diagram has the line Website->>Bank Request payment, and Mermaid shows a parse error. Why? One or two short sentences for a beginner, and the corrected line. Do not create a file, and do not run anything.

Copilot trick, make it small (Ask mode):
My sequence diagram has 14 persons and 40 arrows, and nobody understands it. What can I do? Two short points. Do not create a file, and do not run anything.

Your turn:
You, the cash machine, the bank: and a wrong number.

The finished program is pizza.mmd in this folder.
```

## Lecture 4: Activity and State Diagrams

```text
1. bread.mmd (Agent mode):
Create bread.mmd. Draw a Mermaid activity diagram as a flowchart for baking bread, where heating the oven and making the dough happen at the same time. Only the Mermaid code.

2. parcel_states.mmd (Agent mode):
Create parcel_states.mmd. Draw a Mermaid state diagram for a parcel: created, on the way, delivered, and if nobody is at home, it goes to the parcel shop, and there it is picked up, or after 7 days it goes back. Only the Mermaid code.

3. The next step (Ask mode):
What is the difference between a state diagram and an activity diagram? Two short sentences with an example. Do not create a file, and do not run anything.

Copilot trick, the states that you forgot (Ask mode). First type spaces.mmd yourself:
stateDiagram-v2
    [*] --> On the way
    On the way --> Delivered

Then ask:
My parcel has these states: created, on the way, delivered, in the parcel shop, returned. Which two real situations did I forget? One short line each, with the new state. Do not create a file, and do not run anything.

Your turn:
A washing machine: and if somebody opens the door?

The finished programs are bread.mmd and parcel_states.mmd in this folder.
```

## Lecture 5: Cloud Diagrams in Python

```text
1. photo_app.py (Agent mode):
Create photo_app.py with the Python library diagrams: users go to an AWS load balancer, behind it are two EC2 servers in a cluster with the name Web servers, both use an RDS database and an S3 bucket for the photos. The picture is photo_app.png, from left to right, and it does not open by itself. No comments.

2. The next step (Ask mode):
I get graphviz.backend.execute.ExecutableNotFound: failed to execute 'dot', make sure the Graphviz executables are on your systems' PATH. But pip install diagrams was fine. Why? One or two short sentences, and what I have to do on Windows. Do not create a file, and do not run anything.

3. The next step (Ask mode). First type two_lists.py yourself:
from diagrams import Diagram
from diagrams.aws.compute import EC2
from diagrams.aws.database import RDS
from diagrams.aws.storage import S3
from diagrams.onprem.client import Users

with Diagram("Two lists", filename="two_lists", show=False):
    users = Users("Users")
    web1 = EC2("Web server 1")
    web2 = EC2("Web server 2")
    db = RDS("Database")
    photos = S3("Photos")

    users >> [web1, web2] >> [db, photos]

Then ask:
In the Python library diagrams, I write users >> [web1, web2] >> [db, photos], and get TypeError: unsupported operand type(s) for >>: 'list' and 'list'. Why? One or two short sentences for a beginner, and the corrected lines. Do not create a file, and do not run anything.

Copilot trick, break your plan (Ask mode):
Look at my cloud plan: users, one load balancer, two web servers, one database, one S3 bucket. What happens if one part breaks? A small table with the part, and the answer in at most six words. Do not create a file, and do not run anything.

Your turn:
A second database, only for reading.

Install the library: pip install diagrams
Install Graphviz, too (https://graphviz.org/download/), add it to the PATH, and restart PyCharm.

The finished programs are photo_app.py, photo_app.png and two_lists.py in this folder.
```

## Lecture 6: Case Study: Room Booking

```text
1. The next step (Ask mode):
A company has meeting rooms. An employee books a room for a day and an hour, the system checks if the room is free, and sends a message to all guests. A booking is planned, confirmed, cancelled or finished. First only ask me the three most important questions, that you need for good diagrams. No diagram yet. Do not create a file, and do not run anything.

2. booking_classes.mmd (Agent mode):
Now create booking_classes.mmd: the Mermaid class diagram for the room booking with Employee, Room and Booking. Only the Mermaid code.

3. booking_states.mmd (Agent mode):
Create booking_states.mmd: the Mermaid state diagram for the status of the room booking. Only the Mermaid code.

4. room_booking.py (Agent mode):
Create the Python classes for the room booking from this class diagram, in room_booking.py: Room with name and seats, Employee with name and email, Booking with room, employee, day, hour, guests and a status, and the methods confirm and cancel, which only work in the right status. Use dataclasses and an Enum. No comments.

Without Copilot. Type try_booking.py yourself, and run it:
from datetime import date, time

from room_booking import Booking, Employee, Room

blue = Room("Blue", 8)
emma = Employee("Emma", "emma@example.com")
booking = Booking(blue, emma, date(2027, 3, 1), time(10))

booking.confirm()
print(booking.status.value)
booking.cancel()
print(booking.status.value)

try:
    booking.confirm()
except ValueError as error:
    print(error)

Your turn:
The class Calendar: a list of bookings, and is_free.

The finished programs are booking_classes.mmd, booking_states.mmd, room_booking.py and try_booking.py in this folder.
```
