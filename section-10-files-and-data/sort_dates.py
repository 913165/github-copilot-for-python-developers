from datetime import datetime

dates = ["5.3.2026", "12.1.2026", "20.2.2026", "1.4.2026"]
print(sorted(dates, key=lambda d: datetime.strptime(d, "%d.%m.%Y")))
