from functools import wraps
from time import perf_counter


def stopwatch(function):
    @wraps(function)
    def wrapper(*args, **kwargs):
        start = perf_counter()
        result = function(*args, **kwargs)
        elapsed = perf_counter() - start
        print(f"{function.__name__}: {elapsed:.2f} seconds")
        return result

    return wrapper


@stopwatch
def count_up(number):
    total = 0
    for current in range(1, number + 1):
        total += current
    return total


print(count_up(5_000_000))
