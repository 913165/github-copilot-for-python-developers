import sys

print("Python:", sys.executable)
print("Environment folder:", sys.prefix)
print("Virtual environment:", sys.prefix != sys.base_prefix)
