from time import perf_counter

from pwdlib import PasswordHash

hasher = PasswordHash.recommended()
password = "blue-cat-77"

first = hasher.hash(password)
second = hasher.hash(password)
print(first)
print(second)

start = perf_counter()
correct = hasher.verify(password, first)
milliseconds = (perf_counter() - start) * 1000

print("Right password:", correct)
print("Wrong password:", hasher.verify("wrong-password", first))
print("One check:", milliseconds, "ms")
