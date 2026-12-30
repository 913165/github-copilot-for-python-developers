import tracemalloc

tracemalloc.start()
numbers = [number for number in range(1000000)]
list_sum = sum(numbers)
list_memory = tracemalloc.get_traced_memory()[1]
tracemalloc.stop()

tracemalloc.start()
generator_sum = sum(number for number in range(1000000))
generator_memory = tracemalloc.get_traced_memory()[1]
tracemalloc.stop()

print("List sum:", list_sum)
print("List memory (KB):", int(list_memory / 1024))
print("Generator sum:", generator_sum)
print("Generator memory (KB):", int(generator_memory / 1024))
