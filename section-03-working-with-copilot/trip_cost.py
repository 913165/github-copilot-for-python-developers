import argparse
from decimal import Decimal, InvalidOperation


CATEGORIES = (
    "transportation",
    "lodging",
    "food",
    "activities",
    "shopping",
    "other",
)


def read_amount(label: str) -> Decimal:
    while True:
        raw = input(f"{label}: ").strip()
        if not raw:
            return Decimal("0")
        try:
            amount = Decimal(raw)
            if amount < 0:
                print("Please enter a zero or positive amount.")
                continue
            return amount
        except InvalidOperation:
            print("Please enter a valid number.")


def read_positive_int(label: str, default: int) -> int:
    while True:
        raw = input(f"{label} [{default}]: ").strip()
        if not raw:
            return default
        try:
            value = int(raw)
            if value > 0:
                return value
        except ValueError:
            pass
        print("Please enter a positive whole number.")


def calculate(expenses: dict[str, Decimal], people: int, days: int,
              contingency_percent: Decimal) -> dict[str, Decimal]:
    subtotal = sum(expenses.values(), Decimal("0"))
    contingency = subtotal * contingency_percent / Decimal("100")
    total = subtotal + contingency
    return {
        "subtotal": subtotal,
        "contingency": contingency,
        "total": total,
        "per_person": total / people,
        "per_person_per_day": total / people / days,
    }


def print_report(expenses: dict[str, Decimal], results: dict[str, Decimal],
                 people: int, days: int) -> None:
    print("\nTrip cost summary")
    print("-" * 32)
    for category in CATEGORIES:
        print(f"{category.title():15} ${expenses[category]:,.2f}")
    print("-" * 32)
    print(f"{'Subtotal':15} ${results['subtotal']:,.2f}")
    print(f"{'Contingency':15} ${results['contingency']:,.2f}")
    print(f"{'Total':15} ${results['total']:,.2f}")
    print(f"{'Per person':15} ${results['per_person']:,.2f}")
    print(f"{'Per person/day':15} ${results['per_person_per_day']:,.2f}")
    print(f"\nTrip: {people} {'person' if people == 1 else 'people'}, "
          f"{days} {'day' if days == 1 else 'days'}")


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(description="Calculate the cost of a trip.")
    for category in CATEGORIES:
        parser.add_argument(
            f"--{category}",
            type=Decimal,
            default=None,
            help=f"Cost for {category}",
        )
    parser.add_argument("--people", type=int, default=None)
    parser.add_argument("--days", type=int, default=None)
    parser.add_argument(
        "--contingency",
        type=Decimal,
        default=None,
        help="Contingency percentage (for example, 10)",
    )
    return parser


def main() -> None:
    parser = build_parser()
    args = parser.parse_args()

    supplied_expenses = [
        getattr(args, category) is not None for category in CATEGORIES
    ]

    if any(supplied_expenses) or args.people is not None or args.days is not None:
        expenses = {
            category: getattr(args, category) or Decimal("0")
            for category in CATEGORIES
        }
        people = args.people if args.people is not None else 1
        days = args.days if args.days is not None else 1
        contingency = args.contingency if args.contingency is not None else Decimal("0")
    else:
        print("Enter trip costs (press Enter for 0).\n")
        expenses = {
            category: read_amount(category.title())
            for category in CATEGORIES
        }
        people = read_positive_int("Number of people", 1)
        days = read_positive_int("Number of days", 1)
        contingency = read_amount("Contingency percent")

    if any(amount < 0 for amount in expenses.values()):
        parser.error("all costs must be zero or positive")
    if contingency < 0:
        parser.error("contingency must be zero or positive")
    if people <= 0:
        parser.error("people must be a positive whole number")
    if days <= 0:
        parser.error("days must be a positive whole number")

    results = calculate(expenses, people, days, contingency)
    print_report(expenses, results, people, days)


if __name__ == "__main__":
    main()
