from datetime import datetime

arriving = datetime.strptime("2026-12-30 09:40", "%Y-%m-%d %H:%M")
leaving = datetime.strptime("2026-12-30 12:05", "%Y-%m-%d %H:%M")

duration = leaving - arriving
total_minutes = int(duration.total_seconds() // 60)
hours = total_minutes // 60
minutes = total_minutes % 60
price = (total_minutes + 59) // 60 * 3

print(f"The car was there for {hours} hours {minutes} minutes.")
print(f"The price is {price} euros.")
