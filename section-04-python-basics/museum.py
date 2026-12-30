day = input("Enter a day: ")

match day:
    case "monday":
        print("Closed")
    case "saturday" | "sunday":
        print("Open from 10 to 18")
    case "tuesday" | "wednesday" | "thursday" | "friday":
        print("Open from 9 to 17")
    case _:
        print("This is not a day")
