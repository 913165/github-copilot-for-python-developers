from pathlib import Path

file = Path("tickets.txt")
file.write_text("10")

emma_read = int(file.read_text())
jack_read = int(file.read_text())

emma_saved = emma_read - 2
file.write_text(str(emma_saved))
print("Emma read", emma_read, "and saved", emma_saved)

jack_saved = jack_read - 3
file.write_text(str(jack_saved))
print("Jack read", jack_read, "and saved", jack_saved)

print("In the file:", file.read_text())
print("Correct number:", 10 - 2 - 3)
