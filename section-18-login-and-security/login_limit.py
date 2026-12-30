import time

wrong_logins = {}


def may_try(email):
    now = time.monotonic()
    recent = [t for t in wrong_logins.get(email, []) if now - t < 60]
    wrong_logins[email] = recent
    return len(recent) < 5


def wrong_login(email):
    wrong_logins.setdefault(email, []).append(time.monotonic())


for number in range(1, 8):
    if may_try("emma@example.com"):
        print(number, "may try")
        wrong_login("emma@example.com")
    else:
        print(number, "blocked")
