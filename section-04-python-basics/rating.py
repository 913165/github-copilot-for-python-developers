total = 0
count = 0
rating = input("Enter a rating from 1 to 5, or done: ")

while rating != "done":
    rating = int(rating)
    if 1 <= rating <= 5:
        total += rating
        count += 1
    else:
        print("Only 1 to 5, please.")
    rating = input("Enter a rating from 1 to 5, or done: ")

if count > 0:
    print(f"Average rating: {total / count:.1f}")
else:
    print("No ratings entered.")
