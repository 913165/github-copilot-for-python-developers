import time
from concurrent.futures import ProcessPoolExecutor
from math import isqrt


def count_primes(limit):
    count = 0
    for number in range(2, limit):
        for divisor in range(2, isqrt(number) + 1):
            if number % divisor == 0:
                break
        else:
            count += 1
    return count


if __name__ == "__main__":
    limits = [1_000_000] * 4

    start = time.perf_counter()
    sequential = [count_primes(limit) for limit in limits]
    sequential_time = time.perf_counter() - start

    start = time.perf_counter()
    with ProcessPoolExecutor() as executor:
        parallel = list(executor.map(count_primes, limits))
    parallel_time = time.perf_counter() - start

    print("Sequential counts:", sequential)
    print(f"Sequential time: {sequential_time:.1f} seconds")
    print("Process counts:", parallel)
    print(f"Process time: {parallel_time:.1f} seconds")
