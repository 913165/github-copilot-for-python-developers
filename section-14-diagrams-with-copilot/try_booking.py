from datetime import date, time

from room_booking import Booking, Employee, Room

blue = Room("Blue", 8)
emma = Employee("Emma", "emma@example.com")
booking = Booking(blue, emma, date(2027, 3, 1), time(10))

booking.confirm()
print(booking.status.value)
booking.cancel()
print(booking.status.value)

try:
    booking.confirm()
except ValueError as error:
    print(error)
