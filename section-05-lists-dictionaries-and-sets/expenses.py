expenses = []

while True:
    command = input("Command: ")

    match command:
        case "add":
            name = input("Name: ")
            category = input("Category: ")
            amount = float(input("Amount: "))
            expenses.append({"name": name, "category": category, "amount": amount})
        case "list":
            total = 0
            print(f"{'Name':20} {'Category':15} {'Amount':>10}")
            for expense in expenses:
                print(f"{expense['name']:20} {expense['category']:15} {expense['amount']:10.2f}")
                total += expense["amount"]
            print(f"{'Total':36} {total:10.2f}")
        case "report":
            category_totals = {}
            for expense in expenses:
                category = expense["category"]
                category_totals[category] = category_totals.get(category, 0) + expense["amount"]
            print(f"{'Name':20} {'Category':15} {'Amount':>10}")
            for amount, category in sorted(
                [(amount, category) for category, amount in category_totals.items()],
                reverse=True,
            ):
                print(f"{'':20} {category:15} {amount:10.2f}")
        case "undo":
            if expenses:
                expense = expenses.pop()
                print(f"Removed: {expense['name']}")
            else:
                print("Nothing to undo.")
        case "done":
            break
        case _:
            print("I do not know this command.")
