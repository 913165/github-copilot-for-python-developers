import threading
import time


def make_coffee():
    print("Coffee starts")
    time.sleep(2)
    print("Coffee is ready")


def fry_eggs():
    print("Eggs start")
    time.sleep(3)
    print("Eggs are ready")


def make_toast():
    print("Toast starts")
    time.sleep(1)
    print("Toast is ready")


start = time.perf_counter()

threads = [
    threading.Thread(target=make_coffee),
    threading.Thread(target=fry_eggs),
    threading.Thread(target=make_toast),
]

for thread in threads:
    thread.start()

for thread in threads:
    thread.join()

print(f"Whole time: {time.perf_counter() - start:.1f} seconds")
