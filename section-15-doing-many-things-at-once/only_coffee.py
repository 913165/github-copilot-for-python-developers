import time
from threading import Thread


def make_coffee():
    print("Coffee starts")
    time.sleep(2)
    print("Coffee is ready")


thread = Thread(target=make_coffee)
print("Now I start the thread")
thread.start()
thread.join()
