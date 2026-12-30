# Doing Many Things at Once: Copilot prompts

Copy a prompt, and paste it into the Copilot chat. Copilot can answer a little differently each time.

## Lecture 1: Introduction

```text
1. breakfast.py (Agent mode):
Create breakfast.py. Three jobs: make_coffee takes 2 seconds, fry_eggs takes 3 seconds, make_toast takes 1 second, with time.sleep. Each one prints when it starts and when it is ready. Do them one after the other, and print the whole time in seconds, rounded to 1 digit. Short and simple for a beginner, no type hints, no docstrings and no comments.

2. The next step (Ask mode):
Is a program with threads always faster? One or two short sentences for a beginner. Do not create a file, and do not run anything.

Copilot trick, let it sort your jobs (Ask mode):
Waiting or calculating: sort these jobs: download 100 files, resize 500 photos, ask a database, find prime numbers, wait for the user. A small table with the job, and the word waiting or calculating. Do not create a file, and do not run anything.

Your turn:
Orange juice, 2 seconds: whole time, and best time?

The finished program is breakfast.py in this folder.
```

## Lecture 2: Threads

```text
1. breakfast_threads.py (Agent mode):
Create breakfast_threads.py. The same three jobs as in breakfast.py, but at the same time with threading.Thread. Wait for all of them with join, and print the whole time. Short and simple for a beginner, no type hints, no docstrings and no comments.

2. The next step (Ask mode):
My program starts three threads, and prints Everything is ready at once, before the jobs are done. Why? And which line is missing? One or two short sentences for a beginner. Do not create a file, and do not run anything.

3. The next step (Ask mode). First type only_coffee.py yourself:
import time
from threading import Thread


def make_coffee():
    print("Coffee starts")
    time.sleep(2)
    print("Coffee is ready")


thread = Thread(target=make_coffee())
print("Now I start the thread")
thread.start()
thread.join()

Then ask:
I write Thread(target=make_coffee()), and the coffee is made at once, before start. Why? Show me the corrected line. One or two short sentences for a beginner. Do not create a file, and do not run anything.

4. counter_lock.py (Agent mode):
Create counter_lock.py. Two threads add 1 to the same number, 100000 times each. Use a small class with a lock, so that the result is always 200000. Short and simple for a beginner, no type hints, no docstrings and no comments.

Copilot trick, make it shorter (Agent mode):
Rewrite the threads in breakfast_threads.py with ThreadPoolExecutor, so that I need no start and no join. Only the new lines.

Your turn:
Three downloads: 2, 4 and 3 seconds.

breakfast_pool.py is the short version from the Copilot trick.

The finished programs are breakfast_threads.py, only_coffee.py, counter_lock.py and breakfast_pool.py in this folder.
```

## Lecture 3: Processes

```text
1. primes.py (Agent mode):
Create primes.py. The function count_primes takes a limit, and counts the prime numbers below it, in a simple way. Do it for 60000, 60001, 60002 and 60003, first one after the other, then with ProcessPoolExecutor and map. Print both times, rounded to 1 digit. Use the main guard. Short and simple for a beginner, no type hints, no docstrings and no comments.

2. The next step (Ask mode):
I use processes for a very small job, adding two numbers, and it is slower than before. Why? One or two short sentences for a beginner. Do not create a file, and do not run anything.

3. The next step (Ask mode):
On Windows, my program with ProcessPoolExecutor stops with RuntimeError: An attempt has been made to start a new process before the current process has finished its bootstrapping phase. Why? Show me the missing line. One or two short sentences for a beginner. Do not create a file, and do not run anything.

4. The next step (Ask mode):
Why do threads not help with prime numbers in normal Python, but processes do? One or two short sentences for a beginner. Do not create a file, and do not run anything.

Copilot trick, ask for the right number (Ask mode):
My laptop has 8 cores. How many processes should I start for a long calculation, and how can Python tell me the number of cores? One or two short sentences for a beginner. Do not create a file, and do not run anything.

Your turn:
One million on your computer: how many times faster?

primes.py counts to one million, four times. Change the limits, and compare the times.

The finished program is primes.py in this folder.
```

## Lecture 4: async and await

```text
1. breakfast_async.py (Agent mode):
Create breakfast_async.py. The same three jobs as in breakfast.py, with async def, await asyncio.sleep and asyncio.gather, and print the whole time. Short and simple for a beginner, no type hints, no docstrings and no comments.

2. The next step (Ask mode). First type coffee.py yourself:
import asyncio


async def make_coffee():
    print("Coffee starts")
    await asyncio.sleep(2)
    print("Coffee is ready")


async def main():
    make_coffee()


asyncio.run(main())

Then ask:
I call make_coffee() in my async program, and get RuntimeWarning: coroutine 'make_coffee' was never awaited. Why? Show me the corrected line. One or two short sentences for a beginner. Do not create a file, and do not run anything.

3. The next step (Ask mode):
In my async function, I use time.sleep(2), and suddenly the three jobs run one after the other again. Why? Show me the corrected line. One or two short sentences for a beginner. Do not create a file, and do not run anything.

Copilot trick, a picture from daily life (Ask mode):
What is the difference between a waiter in a restaurant and three cooks, if I think of async and threads? Two short sentences. Do not create a file, and do not run anything.

Your turn:
Orange juice, 2 seconds: still 3 seconds?

The finished programs are breakfast_async.py and coffee.py in this folder.
```

## Lecture 5: Running Tasks Together

```text
1. many_letters.py (Agent mode):
Create many_letters.py. Ten letters are sent with asyncio, each one takes a random time between 0.5 and 1.5 seconds with asyncio.sleep. At most 3 are sent at the same time, with a Semaphore. Print a line when a letter is sent, and the whole time at the end. Short and simple for a beginner, no type hints, no docstrings and no comments.

2. with_timeout.py (Agent mode):
Create with_timeout.py. The function ask_friend waits 5 seconds and then returns an answer. Wait at most 2 seconds with asyncio.timeout, and print No answer, let us go without him, if it takes too long. Short and simple for a beginner, no type hints, no docstrings and no comments.

3. The next step (Ask mode). First type five_friends.py yourself:
import asyncio


async def ask_friend(name):
    await asyncio.sleep(1)
    if name == "Jack":
        raise ConnectionError("phone is off")
    return f"{name} is coming"


async def main():
    names = ["Emma", "Jack", "Olivia", "Noah", "Lily"]
    tasks = [ask_friend(name) for name in names]
    results = await asyncio.gather(*tasks)
    for result in results:
        print(result)


asyncio.run(main())

Then ask:
In asyncio.gather, one of my five tasks raises an error, and I lose the results of the other four. What can I do? Show me the line. One or two short sentences for a beginner. Do not create a file, and do not run anything.

Copilot trick, ask for the modern way (Ask mode):
Rewrite this line with asyncio.TaskGroup: await asyncio.gather(make_coffee(), fry_eggs(), make_toast()). Only the new lines, and one sentence about the difference if one task fails. Do not create a file, and do not run anything.

Your turn:
At most one second for every letter: how many arrive?

breakfast_group.py is the version with TaskGroup.

The finished programs are many_letters.py, with_timeout.py, five_friends.py and breakfast_group.py in this folder.
```

## Lecture 6: Choosing the Right Way

```text
1. The next step (Ask mode):
Make a small table for choosing: many downloads, one long calculation, thousands of chat users, a simple script. For each one: threads, processes, async or nothing, and the reason in at most five words. Do not create a file, and do not run anything.

2. The next step (Ask mode). First type report.py yourself:
import asyncio
import time


def big_report():
    time.sleep(3)
    print("The report is ready")


async def clock():
    for second in range(1, 4):
        await asyncio.sleep(1)
        print("Clock:", second)


async def report():
    big_report()


async def main():
    await asyncio.gather(clock(), report())


asyncio.run(main())

Then ask:
I have this normal function, that takes 5 seconds: def big_report(): time.sleep(5). How can I call it from my async program, without stopping everything else? Only the line, and one short sentence. Do not create a file, and do not run anything.

Your turn:
500 photos: download them, then make them smaller.

The finished program is report.py in this folder.
```

## Lecture 7: Case Study: Price Checker

```text
1. shops.py (Agent mode):
Step 1. Create shops.py. It is a fake internet for testing: the function ask_price takes the name of a shop and a product, waits a random time between 0.5 and 2 seconds with asyncio.sleep, and returns a price. The dictionary PRICES has for Book Corner, Mega Store, Paper Lane and Old Town Shop the price of the product backpack: 49.90, 44.50, 52.00 and 39.99. The shop Old Town Shop raises ConnectionError with the text shop is closed. Short and simple for a beginner, no type hints, no docstrings and no comments.

2. price_checker.py (Agent mode):
Step 2. Create price_checker.py. It uses ask_price from shops.py. It asks all four shops at the same time, waits at most 3 seconds for each one, and never stops because of one bad shop. It prints a line for each shop, sorted by the price, then the shops without an answer with the reason, then the best price, and the whole time. Short and simple for a beginner, no type hints, no docstrings and no comments.

3. The next step (Ask mode):
My price checker asks a real shop every second. What can go wrong, and what should I do? Two short sentences. Do not create a file, and do not run anything.

Copilot trick, test it without waiting (Ask mode):
How do I test price_checker.py without waiting two seconds every time? Two short sentences. Do not create a file, and do not run anything.

Your turn:
35, but it needs four seconds: what would you change?

Test it with: pytest test_price_checker.py

The finished programs are shops.py, price_checker.py and test_price_checker.py in this folder.
```
