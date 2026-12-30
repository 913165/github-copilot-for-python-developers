from enum import StrEnum


class Status(StrEnum):
    NEW = "new"
    PAID = "paid"
    SENT = "sent"


def message(status):
    match status:
        case Status.NEW:
            return "Please pay"
        case Status.PAID:
            return "We pack your order"
        case Status.SENT:
            return "It is on the way"


for status in Status:
    print(f"{status}: {message(status)}")

status = Status("paid")
print(status is Status.PAID)
