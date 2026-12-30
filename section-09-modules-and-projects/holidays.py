from calendar import day_name, isleap, month, weekday

print(month(2028, 2))
print("Is 2028 a leap year?", isleap(2028))
print("14 February 2028 is a", day_name[weekday(2028, 2, 14)])
