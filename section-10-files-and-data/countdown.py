from datetime import date

today = date.today()
target = date(2027, 7, 1)

print(f"Today is {today.day} {today.strftime('%B %Y')}.")
print(f"There are {(target - today).days} days until 1 July 2027.")
print(f"1 July 2027 is a {target.strftime('%A')}.")
