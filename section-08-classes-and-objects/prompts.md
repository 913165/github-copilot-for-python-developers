# Classes and Objects: Copilot prompts

Copy a prompt, and paste it into the Copilot chat. Copilot can answer a little differently each time.

## Lecture 1: Introduction

```text
1. dogs_dict.py (Agent mode):
Create dogs_dict.py. Two dogs are dictionaries with the keys name, age and hungry: Bruno, 4, True, and Bella, 2, False. A function feed takes a dog, sets hungry to False, and prints Bruno eats. A function show takes a dog, and prints a line like Bruno, 4 years, hungry: True. Show Bruno, feed him, and show both dogs. Keep it short and simple for a beginner, no classes and no comments.

2. cat_dict.py (Ask mode). First type cat_dict.py yourself:
cat = {"name": "Luna", "age": 3}
cat["agee"] = 4

print(cat["name"], "is", cat["age"])

Then ask:
My program cat_dict.py has cat = {"name": "Luna", "age": 3}, then cat["agee"] = 4, and then it prints the name and the age. It still says Luna is 3, and there is no error. Why? Explain it in one or two short sentences for a beginner, and show me the corrected line. Do not create a file.

3. dogs.py (Agent mode):
Create dogs.py. It does the same as dogs_dict.py, and prints exactly the same lines, but with a class Dog. The values are name, age and hungry, and the methods are feed and show. Keep it short and simple for a beginner, no type hints, no docstrings and no comments.

Copilot trick, ask for an everyday comparison (Ask mode):
Explain the four words class, object, attribute and method with one everyday example: a hotel. One short line for each word, for a beginner. No code. Do not create a file.

Your turn:
One thing in your room: three values and two actions.

The finished programs are dogs_dict.py, cat_dict.py and dogs.py in this folder.
```

## Lecture 2: Your First Class and Object

```text
1. lamps.py (Agent mode):
Create lamps.py. A class Lamp has the value is_on, which is False at the start, written directly in the class. The method switch turns the lamp on or off, and prints The lamp is on or The lamp is off. Make two lamps, kitchen and bedroom. Switch the kitchen lamp two times, and the bedroom lamp one time. At the end print is_on of both lamps. Keep it short and simple for a beginner, no __init__, no type hints, no docstrings and no comments.

2. robot.py (Agent mode):
Create robot.py in the same style. A class Robot has the value steps, which is 0 at the start. The method walk takes a number, adds it to steps, and prints a line like I walk 5 steps. The method report prints a line like 8 steps in total. Make one robot, let it walk 5 and then 3 steps, and print the report. No __init__.

3. bell.py (Ask mode). First type bell.py yourself:
class Bell:
    def ring():
        print("Ding dong")

front_door = Bell()
front_door.ring()

Then ask:
My program bell.py has class Bell: def ring(): print("Ding dong"), then front_door = Bell() and front_door.ring(). I get TypeError: Bell.ring() takes 0 positional arguments but 1 was given. Why? Explain it in one or two short sentences for a beginner, and show me the corrected line. Do not create a file.

4. fan.py (Ask mode). First type fan.py yourself:
class Fan:
    def start(self):
        print("The fan is running")

fan = Fan
fan.start()

Then ask:
My program fan.py has a class Fan with a method start(self), then fan = Fan, and then fan.start(). I get TypeError: Fan.start() missing 1 required positional argument: 'self'. Why? Explain it in one or two short sentences for a beginner, and show me the corrected line. Do not create a file.

Copilot trick, tell a story: nouns and verbs (Ask mode):
Here is a short story: A washing machine has a program and a number of minutes. It can start and stop. Sometimes the door is open, and then it cannot start. I want to make a class from it. List the nouns that could be values, and the verbs that could be methods. Two short lines, no code. Do not create a file.

Your turn:
A class for a radio: volume 5, louder and quieter, two radios.

The finished programs are lamps.py, robot.py, bell.py and fan.py in this folder.
```

## Lecture 3: __init__ and self

```text
1. suitcase.py (Agent mode):
Create suitcase.py. A class Suitcase gets the owner and the limit in kilos in __init__, and the limit is 20, if I don't say anything. It also starts with weight 0. The method pack takes an item and its kilos. If the suitcase gets heavier than the limit, it prints No space for Boots. If not, it adds the kilos, and prints Emma packs Jacket. The method show prints a line like Emma: 9 of 20 kilos. Emma packs a jacket with 2 kilos and books with 7 kilos. Jack has a limit of 8, and packs boots with 9 kilos. Show both. Keep it short and simple for a beginner, no type hints, no docstrings and no comments.

2. team.py (Agent mode):
Create team.py in the same style. A class Player gets a name and a number. A class Team gets a name, and starts with an empty list of players. The method add takes a player, and puts it into the list. The method show prints the name of the team, and then every player in one line, like 7 Jack. Make the team Lions with Jack, 7, and Olivia, 10, and show it.

3. plant.py (Ask mode). First type plant.py yourself:
class Plant:
    def __init__(self, name):
        name = name

rose = Plant("Rose")
print(rose.name)

Then ask:
My program plant.py has class Plant with def __init__(self, name): name = name. Then rose = Plant("Rose") and print(rose.name). I get AttributeError: 'Plant' object has no attribute 'name'. Why? Explain it in one or two short sentences for a beginner, and show me the corrected line. Do not create a file.

4. backpack.py (Ask mode). First type backpack.py yourself:
class Backpack:
    items = []

    def pack(self, item):
        self.items.append(item)

emma = Backpack()
jack = Backpack()
emma.pack("Map")
print("Jack has", jack.items)

Then ask:
My program backpack.py has class Backpack with items = [] directly in the class, and a method pack(self, item) with self.items.append(item). Emma and Jack each have a Backpack. Only Emma packs a map, but Jack has it, too. Why? Explain it in one or two short sentences for a beginner, and show me the corrected class. Do not create a file.

Copilot trick, first a question, then the class (Ask mode):
I want to write a class CoffeeOrder for a small cafe. Before we write code: which values does every order need at the start, and which values can have a default? Two short lists, no code. Do not create a file.

Your turn:
A phone with a brand and a battery, a call costs one percent per minute.

The finished programs are suitcase.py, team.py, plant.py and backpack.py in this folder.
```

## Lecture 4: Properties

```text
1. heating.py (Agent mode):
Create heating.py. A class Heating has a property temperature. It starts with 20. If somebody sets a value under 5 or over 30, it raises a ValueError with the message Only 5 to 30 degrees. The real value is in _temperature. Make a heating, set it to 23 and print it. Then try to set it to 300, and print the message of the error. At the end print the temperature again. Keep it short and simple for a beginner, no type hints, no docstrings and no comments.

2. garden.py (Agent mode):
Create garden.py in the same style. A class Garden gets a length and a width in meters. It has two properties without a setter: area, and price, which is the area times 12, for the grass. Make a garden with 8 and 5, and print area and price. Then set the length to 10, and print both again.

3. radio.py (Ask mode). First type radio.py yourself:
class Radio:
    def __init__(self):
        self.volume = 5

    @property
    def volume(self):
        return self.volume

    @volume.setter
    def volume(self, value):
        self.volume = value

radio = Radio()
radio.volume = 8
print("Volume:", radio.volume)

Then ask:
My program radio.py has a class Radio with a property volume. The getter is return self.volume, and the setter is self.volume = value. I get RecursionError: maximum recursion depth exceeded. Why? Explain it in one or two short sentences for a beginner, and show me the corrected getter and setter. Do not create a file.

4. trip.py (Ask mode). First type trip.py yourself:
class Trip:
    def __init__(self, km, hours):
        self.km = km
        self.hours = hours

    @property
    def speed(self):
        return self.km / self.hours

trip = Trip(120, 2)
print(trip.speed())

Then ask:
My program trip.py has a class Trip with a property speed, and then print(trip.speed()). I get TypeError: 'float' object is not callable. Why? Explain it in one or two short sentences for a beginner, and show me the corrected line. Do not create a file.

Copilot trick, which wrong values can somebody set? (Ask mode):
Look at garden.py. Which wrong values can somebody set, so that the result makes no sense? Give me three short examples, and what the class should do then. No code. Do not change any file.

Your turn:
A student with a grade from 1 to 6, and a property called passed.

The finished programs are heating.py, garden.py, radio.py and trip.py in this folder.
```

## Lecture 5: Class and Static Methods

```text
1. tickets.py (Agent mode):
Create tickets.py. A class Ticket has the class variable sold, which is 0. __init__ takes a name and a price, and adds 1 to Ticket.sold. A class method report prints a line like 3 tickets sold. A class method for_child takes a name, and returns a ticket with the price 5. Make tickets for Emma and Jack with the price 12, and one child ticket for Lily. Print the name and the price of Lily's ticket, and then the report. Keep it short and simple for a beginner, no type hints, no docstrings and no comments.

2. login_name.py (Agent mode):
Create login_name.py in the same style. A class User gets a name in __init__. A static method is_valid takes a text, and returns True if it has 3 to 10 characters and only letters. A class method from_email takes an email like olivia@mail.com, and returns a User with the part before the @. Print is_valid for Jack, for Jo and for Emma99, and then the name of a user from olivia@mail.com.

3. visitor.py (Ask mode). First type visitor.py yourself:
class Visitor:
    count = 0

    def __init__(self, name):
        self.name = name
        self.count += 1

Visitor("Emma")
Visitor("Jack")
print("Visitors:", Visitor.count)

Then ask:
My program visitor.py has a class Visitor with count = 0 in the class, and self.count += 1 in __init__. I make two visitors, but Visitor.count is still 0. Why? Explain it in one or two short sentences for a beginner, and show me the corrected line. Do not create a file.

4. train.py (Ask mode). First type train.py yourself:
class Train:
    def __init__(self, city):
        self.city = city

    def announce(self):
        print("Next stop:", self.city)

Train.announce()

Then ask:
My program train.py has a class Train with __init__(self, city) and a normal method announce(self). I call Train.announce(), and I get TypeError: Train.announce() missing 1 required positional argument: 'self'. Why? Explain it in one or two short sentences for a beginner, and show me the corrected lines for the city Oslo. Do not create a file.

Copilot trick, a table with your own columns (Ask mode):
Make a small table for a beginner with three rows: normal method, class method, static method. The columns are: first parameter, what it knows, when I use it. Very short words, no other text. Do not create a file.

Your turn:
Count all pizzas, and Pizza.margherita() costs 8.

The finished programs are tickets.py, login_name.py, visitor.py and train.py in this folder.
```

## Lecture 6: Inheritance

```text
1. vehicles.py (Agent mode):
Create vehicles.py. A class Vehicle gets a name and a speed. The method describe prints a line like Bus drives 80 km per hour. A class Truck is a child of Vehicle, and also gets a load. Its describe prints the line of the parent with super, and then a line like It carries 12 tons. Make a vehicle Bus with 80, and a truck Big Red with 90 and 12, and describe both. Keep it short and simple for a beginner, no type hints, no docstrings and no comments.

2. staff.py (Agent mode):
Create staff.py in the same style. A class Employee gets a name and a salary, and the method pay returns the salary. A class Manager is an Employee, and pay returns 500 more. A class Cook is an Employee, it also gets extra hours, and pay adds 20 for each extra hour. Make Emma, an employee with 2000, Jack, a manager with 3000, and Olivia, a cook with 2200 and 10 extra hours. Print the name and the pay of each one. At the end print if Jack is an Employee.

3. house.py (Ask mode). First type house.py yourself:
class House:
    def __init__(self, rooms):
        self.rooms = rooms

class Hotel(House):
    def __init__(self, rooms, stars):
        self.stars = stars

hotel = Hotel(80, 4)
print(hotel.rooms, "rooms")

Then ask:
My program house.py has a class House with __init__(self, rooms), which saves the rooms, and a class Hotel(House) with __init__(self, rooms, stars), which only saves the stars. For print(hotel.rooms) I get AttributeError: 'Hotel' object has no attribute 'rooms'. Why? Explain it in one or two short sentences for a beginner, and show me the corrected __init__ of Hotel. Do not create a file.

4. kitchen.py (Ask mode). First type kitchen.py yourself:
class Oven:
    def heat(self):
        print("180 degrees")

class Kitchen(Oven):
    pass

kitchen = Kitchen()
kitchen.heat()
print("Is it an oven?", isinstance(kitchen, Oven))

Then ask:
My program kitchen.py has a class Oven with a method heat, and class Kitchen(Oven): pass. It works, but isinstance(kitchen, Oven) is True, and a kitchen is not an oven. What is better? Explain it in one or two short sentences for a beginner, and show me the corrected class Kitchen. Do not create a file.

Copilot trick, is-a or has-a? (Ask mode):
Is it is-a or has-a? Car and engine, cat and animal, library and book, guitar and instrument, phone and battery. One short line for each pair, no other text. Do not create a file.

Your turn:
A phone, a smart phone, and a camera: parent or value?.

The finished programs are vehicles.py, staff.py, house.py and kitchen.py in this folder.
```

## Lecture 7: Polymorphism

```text
1. band.py (Agent mode):
Create band.py. Three classes: Guitar, Drums and Piano. Each one has a method play, which returns a sound: Strum strum, Boom boom, and Pling pling. A function concert takes a list of instruments, and prints for each one the name of its class and its sound, in one line like Guitar: Strum strum. Call it with all three. Keep it short and simple for a beginner, no inheritance, no type hints, no docstrings and no comments.

2. payments.py (Agent mode):
Create payments.py. An abstract class Payment has an abstract method pay, which takes an amount. Card prints a line like Card: 30 paid. Voucher starts with a value, and pay takes the amount from it, and prints a line like Voucher: 30 paid, 20 left. Both are Payments. A function checkout takes an amount and a payment, prints Please wait, and calls pay. Use it for 30 with a card, and for 30 with a voucher of 50. Keep it short and simple for a beginner, no type hints, no docstrings and no comments.

3. zoo.py (Ask mode). First type zoo.py yourself:
class Lion:
    def speak(self):
        return "Roar"

class Snake:
    def speek(self):
        return "Hiss"

for animal in [Lion(), Snake()]:
    print(animal.speak())

Then ask:
My program zoo.py has class Lion with the method speak, and class Snake with the method speek. A loop calls animal.speak() for both. I get AttributeError: 'Snake' object has no attribute 'speak'. Did you mean '.speek' instead of '.speak'? Why? Explain it in one or two short sentences for a beginner, and show me the corrected line. Do not create a file.

4. games.py (Ask mode). First type games.py yourself:
from abc import ABC, abstractmethod

class Game(ABC):
    @abstractmethod
    def play(self):
        pass

class Chess(Game):
    def start(self):
        print("Chess started")

chess = Chess()

Then ask:
My program games.py has an abstract class Game with the abstract method play, and class Chess(Game) with only a method start. For chess = Chess() I get TypeError: Can't instantiate abstract class Chess without an implementation for abstract method 'play'. Why? Explain it in one or two short sentences for a beginner, and show me the corrected method. Do not create a file.

Copilot trick, say what it must not touch (Agent mode):
Add a third way to pay to payments.py: Cash gets the money that the customer gives, and pay prints a line like Cash: 30 paid, 20 back. Use it for 30 with 50 in cash. Do not touch Payment, Card, Voucher and checkout.

Your turn:
Circle, square and rectangle: a list, and one loop for all areas.

games.py and payments.py use an abstract class. The answer for the third way to pay changes payments.py.

The finished programs are band.py, payments.py, zoo.py and games.py in this folder.
```

## Lecture 8: Special Methods

```text
1. playlist.py (Agent mode):
Create playlist.py. A class Playlist gets a name, and starts with an empty list of songs. The method add takes a title. __str__ returns a text like Road trip: 3 songs. __len__ returns the number of songs. __contains__ checks if a title is in the list. Make the playlist Road trip with Blue Sky, Night Bus and Hello Sun. Print the playlist, then len, and then if Night Bus is in it. Keep it short and simple for a beginner, no type hints, no docstrings and no comments.

2. duration.py (Agent mode):
Create duration.py in the same style. A class Duration gets minutes. __str__ returns a text like 1 h 30 min. __add__ returns a new Duration with the sum. __eq__ and __lt__ compare the minutes. Make film with 90 and dinner with 45. Print film plus dinner, then if dinner is less than film, then if film is equal to Duration(90), and then the longest of both with max.

3. song.py (Ask mode). First type song.py yourself:
class Song:
    def __init__(self, title):
        self.title = title

    def __str__(self):
        print("Song:", self.title)

print(Song("Morning Rain"))

Then ask:
My program song.py has a class Song with def __str__(self): print("Song:", self.title). For print(Song("Morning Rain")) I get TypeError: Song.__str__() must return a str, not NoneType. Why? Explain it in one or two short sentences for a beginner, and show me the corrected line. Do not create a file.

4. coin.py (Ask mode). First type coin.py yourself:
class Coin:
    def __init__(self, value):
        self.value = value

print(Coin(5) == Coin(5))

Then ask:
My program coin.py has a class Coin with a value in __init__, and nothing else. print(Coin(5) == Coin(5)) shows False. Why? Explain it in one or two short sentences for a beginner, and show me the method that I need. Do not create a file.

Copilot trick, ask which special methods fit (Ask mode):
Look at playlist.py. Which three other special methods would be useful for this class? For each one, show me the line that a user could write then, and what it does, in a few words. Do not change any file.

Your turn:
A shopping bag: print, len, and bag + bag.

The finished programs are playlist.py, duration.py, song.py and coin.py in this folder.
```

## Lecture 9: Data Classes

```text
1. book.py (Agent mode):
Create book.py. A dataclass Book has a title, an author, and pages. The method is_long returns True for more than 300 pages. Make two books with the same values: River Stories by Emma Hill, with 320 pages. Print the first book, print if both are equal, and print is_long of the first book. Keep it short and simple for a beginner, no docstrings and no comments.

2. parcels.py (Agent mode):
Create parcels.py in the same style. A dataclass Parcel has kilos and city. Nobody can change a parcel later, and parcels can be sorted by kilos. A dataclass Van has a driver and a list of parcels, which is empty at the start. Load the parcels 8 Oslo, 3 Paris and 5 Rome into the van of Jack, and print the parcels sorted. At the end try to set kilos of the first parcel to 1, and print the name of the error class.

3. basket.py (Ask mode). First type basket.py yourself:
from dataclasses import dataclass

@dataclass
class Basket:
    owner: str
    items: list = []

print(Basket("Emma"))

Then ask:
My program basket.py has a dataclass Basket with owner: str and items: list = []. I get ValueError: mutable default <class 'list'> for field items is not allowed: use default_factory. Why? Explain it in one or two short sentences for a beginner, and show me the corrected line. Do not create a file.

4. seat.py (Ask mode). First type seat.py yourself:
from dataclasses import dataclass

@dataclass
class Seat:
    row: int
    number = 1

print(Seat(4, 12))

Then ask:
My program seat.py has @dataclass, class Seat, and in it row: int, and number = 1. For Seat(4, 12) I get TypeError: Seat.__init__() takes 2 positional arguments but 3 were given. Why? Explain it in one or two short sentences for a beginner, and show me the corrected line. Do not create a file.

Copilot trick, when should I NOT use it? (Ask mode):
When should I not use a dataclass, but a normal class? Give me three short rules for a beginner, with one small example each. No code. Do not create a file.

Your turn:
A song with title, artist and seconds: sort three of them.

The finished programs are book.py, parcels.py, basket.py and seat.py in this folder.
```

## Lecture 10: Enums

```text
1. traffic_light.py (Agent mode):
Create traffic_light.py. An enum Light has RED, GREEN and YELLOW, with the values 60, 45 and 5, which are the seconds. A function next_light takes a light, and returns the next one: after red comes green, after green comes yellow, and after yellow comes red. Start with red, and print the name and the seconds of four lights in a loop, in a line like RED 60 seconds. Keep it short and simple for a beginner, no type hints, no docstrings and no comments.

2. orders.py (Agent mode):
Create orders.py in the same style. A StrEnum Status has NEW, PAID and SENT, with the values new, paid and sent. A function message uses match: for new it returns Please pay, for paid it returns We pack your order, and for sent it returns It is on the way. First print all statuses in a loop, each with its message, in one line like new: Please pay. Then make a status from the text paid, and print if it is Status.PAID.

3. door_state.py (Ask mode). First type door_state.py yourself:
from enum import Enum

class Door(Enum):
    OPEN = "open"
    CLOSED = "closed"

door = Door.OPEN
print(door == "open")

Then ask:
My program door_state.py has an enum Door with OPEN = "open" and CLOSED = "closed". I write door = Door.OPEN, and then print(door == "open") shows False. Why? Explain it in one or two short sentences for a beginner, and show me the corrected line. Do not create a file.

4. size.py (Ask mode). First type size.py yourself:
from enum import Enum

class Size(Enum):
    SMALL = "S"
    LARGE = "L"

shirt = Size("small")
print(shirt.name)

Then ask:
My program size.py has an enum Size with SMALL = "S" and LARGE = "L". For Size("small") I get ValueError: 'small' is not a valid Size. Why? Explain it in one or two short sentences for a beginner, and show me the two correct ways to get the small size. Do not create a file.

Copilot trick, which values should be an enum? (Ask mode):
A pizza order in my program has these values: name, size (small, medium or large), price, street, payment (cash or card), and note. Which of them should be an enum, and how do I recognize it? One short line for each enum, and then one simple rule. No code. Do not create a file.

Your turn:
The days of the week, and a function is_weekend.

The finished programs are traffic_light.py, orders.py, door_state.py and size.py in this folder.
```

## Lecture 11: Case Study: Gym Members

```text
1. Step 1, the plan and the member (Agent mode):
Create gym.py, step 1. An enum Plan has BASIC and PLUS. The values are the visits per month: 4 and 12. A dataclass Member has a name, a plan, and visits, which is 0 at the start. A property visits_left returns the visits of the plan minus the visits. Make Emma with BASIC, and print her and her visits_left. Keep it short and simple for a beginner, no docstrings and no comments.

2. Step 2, the gym, in the same chat (Agent mode):
Step 2 in gym.py. Add an exception NoVisitsLeft. Add a class Gym with a name and an empty dictionary of members. The method add puts a member into the dictionary, with the name as key. The method check_in takes a name. If the member has no visits left, it raises NoVisitsLeft with a message like Emma has no visits left. If not, it adds one visit, and prints a line like Welcome Emma, 3 visits left. Make the gym City Gym with Emma, BASIC, and Jack, PLUS. Check in Emma five times in a loop and catch the error, then check in Jack. Remove the old prints.

3. Somebody who is not a member (Ask mode):
I call gym.check_in("Olivia") in gym.py, and I get KeyError: 'Olivia'. Olivia is not a member. What is the best small change, so that the message is clear? Explain it in one or two short sentences for a beginner, and show me only the new lines. Do not change the file.

4. Step 3, the extras, in the same chat (Agent mode):
Step 3 in gym.py. Give Gym the special methods __len__, which returns the number of members, and __str__, which returns a text like City Gym: 2 members. Add a method new_month, which sets the visits of all members to 0. At the end print the gym, start a new month, and check in Emma again. Change nothing else.

Copilot trick, ask for a map of your classes (Ask mode):
Look at gym.py. Make a small table for a beginner: every class in the first column, what it is responsible for in the second, and which other class it knows in the third. Very short words, no other text. Do not change the file.

Your turn:
A method upgrade(name), which changes the plan to PLUS.

Test line for step 2: gym.check_in("Olivia")

The finished program is gym.py in this folder.
```
