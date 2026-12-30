import time

numbers_list = list(range(1000000))
numbers_set = set(range(1000000))

start = time.perf_counter()
for _ in range(100):
    999999 in numbers_list
list_time = time.perf_counter() - start

start = time.perf_counter()
for _ in range(100):
    999999 in numbers_set
set_time = time.perf_counter() - start

print(f"List: {list_time:.5f}")
print(f"Set: {set_time:.5f}")
