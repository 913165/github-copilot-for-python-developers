import threading


class Counter:
    def __init__(self):
        self.value = 0
        self.lock = threading.Lock()

    def add_one(self):
        with self.lock:
            self.value += 1


counter = Counter()


def count():
    for _ in range(100000):
        counter.add_one()


threads = [threading.Thread(target=count) for _ in range(2)]

for thread in threads:
    thread.start()

for thread in threads:
    thread.join()

print(counter.value)
