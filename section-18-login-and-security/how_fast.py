import hashlib
from time import perf_counter

from pwdlib import PasswordHash

hasher = PasswordHash.recommended()
password = "blue-cat-77"
password_hash = hasher.hash(password)

count = 0
end = perf_counter() + 1
while perf_counter() < end:
    hashlib.sha256(password.encode()).hexdigest()
    count += 1
print("SHA-256 hashes:", count)

count = 0
end = perf_counter() + 1
while perf_counter() < end:
    hasher.verify(password, password_hash)
    count += 1
print("Argon2 checks:", count)
