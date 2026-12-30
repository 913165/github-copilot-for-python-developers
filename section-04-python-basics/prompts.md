# Python Basics: Copilot prompts

Copy a prompt, and paste it into the Copilot chat. Copilot can answer a little differently each time.

## Lecture 1: Introduction

```text
1. The ticket machine (Agent mode):
Create tickets.py, a small cinema ticket machine. Ask for my name, my age, and how many tickets I want. One ticket costs 8, but only 5 if I am under 12. Print one line for each ticket, like Ticket 1 for Emma, and then the total price. Example: Emma, 10 years, 2 tickets, total 10. Keep it short and simple for a beginner, no functions, no checks and no comments.

2. Copilot trick, ask inside your code:
Select one line, click the right mouse button, and open the inline chat. Then write: What does this line do?

Your turn:
Write the ticket prompt in your own words, and run the program with your name.

The finished program is tickets.py in this folder.
```

## Lecture 2: Variables and Data Types

```text
1. Four facts about Bruno (Agent mode):
Create pet.py. Store four facts about my dog in variables: the name is Bruno, the age is 3, the weight is 12.5, and he is vaccinated. Then print each value together with its type. Example: Bruno <class 'str'>. Keep it short and simple for a beginner, no functions, no loops and no comments.

2. The birthday, in the same chat:
Today is Bruno's birthday. At the end of the program, make him one year older and print his new age. Change nothing else.

3. The wrong result (Ask mode). First type food.py yourself:
bags = "2"
print(bags * 3)

Then ask:
My program food.py has two lines: bags = "2" and print(bags * 3). I want to see 6, but it shows 222. Why? Explain it in one or two short sentences for a beginner, and show me the corrected line. Do not create a file.

Copilot trick, rename with the Tab key:
Settings > GitHub Copilot > Completions > Enable Next Edit Suggestions (NES). Then change a variable name in one place, and press Tab for the other places.

Your turn:
Store four facts about yourself, one for each type (string, integer, float, boolean), and print them.

The finished programs are pet.py and food.py (corrected) in this folder.
```

## Lecture 3: Numbers and Calculations

```text
1. The party (Agent mode):
Create party.py. There are 23 sweets and 4 children at a party. Store both numbers in variables. Show how many sweets each child gets, and how many are left. Only whole sweets. Example: Each child gets 5, and 3 are left. Keep it short and simple for a beginner, no functions, no input and no comments.

2. The film, in the same chat:
Create film.py in the same style. A film takes 135 minutes. Show it in hours and minutes. Example: The film takes 2 hours and 15 minutes.

3. The wrong average (Ask mode). First type marks.py yourself:
print(4 + 5 + 9 / 3)

Then ask:
My program marks.py has one line: print(4 + 5 + 9 / 3). I want the average of three marks, and that is 6, but it shows 12.0. Why? Explain it in one or two short sentences for a beginner, and show me the corrected line. Do not create a file.

4. The strange number (Ask mode). First type small.py yourself:
print(0.1 + 0.2)

Then ask:
print(0.1 + 0.2) shows 0.30000000000000004. Is Python wrong? Explain it in one or two short sentences for a beginner, and show me the line that prints 0.3. Do not create a file.

Copilot trick, comment first and code after (sale.py):
price = 50
# new price with 20 percent discount
Then wait for the grey line, and press Tab. Check it with easy numbers.

Your turn:
How many weeks and days are 100 days? Use // and %.
Answer: 14 weeks and 2 days.

The finished programs are party.py, film.py, marks.py, small.py and sale.py in this folder.
```

## Lecture 4: Working with Text

```text
1. The name badge (Agent mode):
Create badge.py. A visitor typed her name in a hurry: "  emma wilson ". Store it in a variable. Remove the spaces around it and write the first letters big. Then print the clean name, how many characters it has, and its first letter. Example: Emma Wilson, 11, E, each in its own line. Keep it short and simple for a beginner, no functions, no input and no comments.

2. The hidden phone number, in the same chat:
Create phone.py in the same style. The phone number is "9876543210". Hide it, and show only the last four digits. Put a star for every hidden digit. Example: ******3210

3. The text that doesn't change (Ask mode). First type city.py yourself:
city = "pune"
city.upper()
print(city)

Then ask:
My program city.py has three lines: city = "pune", then city.upper(), then print(city). I want to see PUNE, but it shows pune. Why? Explain it in one or two short sentences for a beginner, and show me the corrected line. Do not create a file.

Copilot trick, fix an error in the code:
Type print('It's late') and PyCharm shows a red line. Click on it with the right mouse button, open GitHub Copilot, and choose Fix This.

Your turn:
Write your full name in small letters. Then print it with big first letters, and show only the last three letters.

The finished programs are badge.py, phone.py, city.py and late.py in this folder.
```

## Lecture 5: Taking Input from the User

```text
1. The dinner bill (Agent mode):
Create dinner.py. Some friends share the bill after dinner. Ask for the bill, which can have decimals like 50.40, and then ask how many friends there are. Print how much each friend pays. Example: 50.40 and 4 friends, each pays 12.6. Keep it short and simple for a beginner, no functions, no checks and no comments.

2. The savings, in the same chat:
Create savings.py in the same style. Ask for a name and how much money this person saves every week, a whole number. People type their name in a hurry, so remove the spaces around it and write the first letters big. A year has 52 weeks. Print one line like this: Rohan saves 520 in a year

3. Two and three make twenty-three (Ask mode). First type fruit.py yourself:
apples = input("Apples: ")
oranges = input("Oranges: ")
print(apples + oranges)

Then ask:
My program fruit.py has three lines: apples = input("Apples: "), then oranges = input("Oranges: "), then print(apples + oranges). I type 2 and 3 and want to see 5, but it shows 23. Why? Explain it in one or two short sentences for a beginner, and show me the corrected lines. Do not create a file.

Copilot trick, let Copilot be a difficult user (Ask mode, with dinner.py open):
Be a difficult user of dinner.py. Give me four things I could type that break the program. One short line each, with the reason in a few words. Do not change any file.

Your turn:
Ask for a name and the year of birth, and print how old this person is this year.

The finished programs are dinner.py, savings.py and fruit.py in this folder.
```

## Lecture 6: Printing Neatly with f-strings

```text
1. The party invitation (Agent mode):
Create invite.py, a small party invitation. Store the guest name Emma, the day Friday and the table number 5 in variables. Print two lines with f-strings: Dear Emma, the party is on Friday. and then: Your table is number 5. Keep it short and simple for a beginner, no functions, no input and no comments.

2. The receipt, in the same chat:
Create receipt.py in the same style. A shop sells a pen for 1.5, a notebook for 12 and a bag for 34.75. Print a receipt with f-strings: one line for each item and then the total. The names start on the left, the prices are in a straight column on the right, and every price has two digits after the point. Use the same widths in every line.

3. The forgotten f (Ask mode). First type city_sign.py yourself:
city = "Mumbai"
print("Welcome to {city}")

Then ask:
My program city_sign.py has two lines: city = "Mumbai", then print("Welcome to {city}"). I want to see Welcome to Mumbai, but it shows Welcome to {city}. Why? Explain it in one or two short sentences for a beginner, and show me the corrected line. Do not create a file.

Copilot trick, make a long line short. Type library.py:
name = "Rohan"
books = 3
day = "Monday"
print("Hello " + name + ", please bring back " + str(books) + " books on " + day + ".")

Select the last line, click the right mouse button, open GitHub Copilot, and choose Simplify This.

Your turn:
Print a receipt for your last lunch, with three things and the total.

The finished programs are invite.py, receipt.py, city_sign.py and library.py in this folder.
```

## Lecture 7: Decisions with if and else

```text
1. The pizza delivery (Agent mode):
Create delivery.py for a pizza shop. Ask for the price of the order, which can have decimals. The delivery is free from 40 on, otherwise it costs 5. Use if and else. Print the delivery price and the total with f-strings and two digits after the point. Example: order 28.50, Delivery: 5.00, Total: 33.50. Keep it short and simple for a beginner, no functions, no checks and no comments.

2. What should I wear, in the same chat:
Create clothes.py in the same style. Ask for the temperature outside, a whole number. Below 10 print Take a warm coat. Below 20 print Take a jacket. Otherwise print A T-shirt is fine. Then ask if it rains, yes or no. If it rains and the temperature is below 20, also print Wear boots. Big and small letters in yes should both work.

3. Only bronze? (Ask mode). First type medal.py yourself:
points = 80
if points > 10:
    print("Bronze")
elif points > 50:
    print("Gold")

Then ask:
My program medal.py has five lines: points = 80, then if points > 10: print("Bronze"), then elif points > 50: print("Gold"). With 80 points I want to see Gold, but it shows Bronze. Why? Explain it in one or two short sentences for a beginner, and show me the corrected lines. Do not create a file.

Copilot trick, test the border (Ask mode, with delivery.py open):
Which three order prices should I try in delivery.py to test the border? Answer with a small table: order, delivery, total. Do not change any file.

Your turn:
Ask for a number, and print if it is even or odd. The percent sign helps you.

The finished programs are delivery.py, clothes.py and medal.py in this folder.
```

## Lecture 8: for Loops

```text
1. The steps (Agent mode):
Create steps.py. Emma counts her steps on four days: 4200, 8100, 6500 and 9200. Store them in a list. Use a for loop: print each number in its own line and add it to a total. After the loop print the total with an f-string, like Total: 28000 steps. Keep it short and simple for a beginner, no functions, no sum, no input and no comments.

2. The times table, in the same chat:
Create times_table.py in the same style. Ask for a number, and print its times table from 1 to 10 with a for loop and range. Example for 7: 7 x 1 = 7, then 7 x 2 = 14, each in its own line.

3. The missing floor (Ask mode). First type lift.py yourself:
for floor in range(1, 5):
    print(f"Floor {floor}")

Then ask:
My program lift.py has two lines: for floor in range(1, 5): and then print(f"Floor {floor}"). My house has 5 floors, but it only shows floor 1 to 4. Why? Explain it in one or two short sentences for a beginner, and show me the corrected lines. Do not create a file.

Copilot trick, watch the loop in slow motion (Ask mode, with steps.py open):
Show me the loop in steps.py in slow motion. Make a small table with one row for each round: round, step, total. Do not change any file.

Your turn:
Count down from ten to one, and then print: Happy New Year

The finished programs are steps.py, times_table.py and lift.py in this folder.
```

## Lecture 9: while Loops

```text
1. The bike (Agent mode):
Create bike.py. Jack wants a bike for 200 and saves 45 every week. Use a while loop: as long as he does not have enough money, add one week and add the money. Print the week and the money in every round, like Week 1: 45. After the loop print: Jack can buy the bike after 5 weeks. Keep it short and simple for a beginner, no functions, no input and no comments.

2. The checkout, in the same chat:
Create checkout.py in the same style, for a small shop. Use while True: ask for a price again and again, with the question Price or done: and stop with break when I type done. Use float for the prices. Add them up, and print the total at the end with two digits after the point. You can use input here.

3. The endless loop (Ask mode). First type coffee.py yourself:
cups = 3
while cups > 0:
    print("I drink a cup of coffee")

It never stops, so click the red button in the Run window. Then ask:
My program coffee.py has three lines: cups = 3, then while cups > 0: and then print("I drink a cup of coffee"). I have only 3 cups, but it never stops. Why? Explain it in one or two short sentences for a beginner, and show me the corrected lines. Do not create a file.

Copilot trick, ask about only a few lines (Ask mode, with bike.py open):
Select the while loop, click the right mouse button, and choose Add to Agent Context. Then ask:
Which change could make this loop run forever? Answer in one or two short sentences for a beginner. Do not change any file.

Your turn:
Ask for a password again and again, until the user types the right one.

The finished programs are bike.py, checkout.py and coffee.py in this folder.
```

## Lecture 10: match and case

```text
1. The museum (Agent mode):
Create museum.py. Ask for a day and print when the museum is open. Use match and case. On monday print Closed. On saturday or sunday print Open from 10 to 18. On tuesday, wednesday, thursday or friday print Open from 9 to 17. For everything else print This is not a day. The user types small letters. Keep it short and simple for a beginner, no functions, no checks and no comments.

2. The robot, in the same chat:
Create robot.py in the same style. I give commands to a small robot again and again. Use while True, command.split() and match and case. The commands are: go and a number of steps, like go 5, then print The robot goes 5 steps. turn and a direction, like turn left, then print The robot turns left. stop ends the loop with break. For everything else print I do not understand.

3. No tea (Ask mode). First type drink.py yourself:
drink = input("Tea or juice? ")
match drink:
    case "tea":
        print("Here is your tea")
    case "juice":
        print("Here is your juice")

Type Tea with a big letter. Then ask:
My program drink.py has these lines: drink = input("Tea or juice? "), then match drink: with case "tea": print("Here is your tea") and case "juice": print("Here is your juice"). I type Tea and nothing happens. Why? Explain it in one or two short sentences for a beginner, and show me the corrected line. Do not create a file.

Copilot trick, change code without the chat window. Type traffic.py:
light = "yellow"

if light == "red":
    print("Stop")
elif light == "yellow":
    print("Slow down")
elif light == "green":
    print("Go")
else:
    print("The light is broken")

Select the lines from if to the end, press Ctrl+Shift+G, and type:
Change this to match and case

Your turn:
Ask for a month, and print the season.

The finished programs are museum.py, robot.py, drink.py and traffic.py in this folder.
```

## Lecture 11: Fixing Copilot's Mistakes

```text
1. The car park (Agent mode):
Create parking.py. Parking costs 3 per hour. Ask how many minutes the car was there, and print the price with two digits after the point. Keep it short and simple for a beginner, no functions and no comments.

2. Tell Copilot what is wrong, in the same chat:
The price in parking.py is wrong. I typed 90 minutes and got 4.50. I expected 6.00, because every hour that has started must be paid in full. Please fix it, and keep it simple.

3. The hotel rating (Agent mode, new chat):
Create rating.py. Guests of a hotel type a rating from 1 to 5, again and again, until somebody types done. Then print the average with one digit after the point. Keep it short and simple for a beginner, no functions and no comments.

4. Tell Copilot what is wrong, in the same chat:
In rating.py I typed 4, 5, 50 and done, and got the average 19.7. I expected 4.5, because 50 is not a rating from 1 to 5. The program should print Only 1 to 5, please. and not count this number. Please fix it, and keep it simple.

Copilot trick, let Copilot check its own work (Ask mode, with parking.py open):
Now check your own work in parking.py. Give me two inputs that could still go wrong. One short line each, with the reason in a few words. Do not change any file.

How to describe a mistake:
What I typed, what I got, what I expected, and the reason.

Your turn:
Repair the car park, so that -1 shows a message.

Copilot can answer a little differently each time, so you may see other mistakes than here. The three steps stay the same.

The finished programs are parking.py and rating.py in this folder.
```

## Lecture 12: Case Study: Cafe Bill

```text
Step 1, the orders (Agent mode):
Create cafe.py for a small cafe. The menu: coffee 3.50, tea 2.80, cake 4.20. Use while True and ask Order or done: again and again, small and big letters both work. done ends the loop with break. Use match and case for the price. If it is not on the menu, print Sorry, we do not have this. and ask again with continue. Then ask How many? and add everything to a total. At the end print the total with two digits after the point. Keep it short and simple for a beginner, no functions, no lists, no checks and no comments.

Step 2, the discount, in the same chat:
Add a discount to cafe.py. From 20 on, the guest gets 10 percent. Below 20 the discount is 0. Use if and else. At the end print three lines: Total, Discount and To pay. Change nothing else.

Step 3, the bill, in the same chat. This is also the Copilot trick: show it, don't explain it.
At the end, cafe.py should print a bill that looks exactly like this. Collect the lines in a text variable called bill, no lists. Change nothing else.
------------------------
2 x coffee          7.00
4 x cake           16.80
------------------------
Total              23.80
Discount           -2.38
To pay             21.42

Test order for every step:
coffee, 2, pizza, Cake, 4, done

Your turn:
Order ten teas, and look closely at the bill. One line is not straight. Find it, and repair it with Copilot.

The finished program is cafe.py in this folder.
```
