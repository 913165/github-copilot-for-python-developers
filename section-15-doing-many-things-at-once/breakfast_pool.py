import time
from concurrent.futures import ThreadPoolExecutor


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

with ThreadPoolExecutor() as executor:
    executor.submit(make_coffee)
    executor.submit(fry_eggs)
    executor.submit(make_toast)

print(f"Whole time: {time.perf_counter() - start:.1f} seconds")
